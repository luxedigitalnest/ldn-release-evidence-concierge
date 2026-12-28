"""Only a connected Sprites 2 GitHub gateway, only allowlisted public repository GETs."""
import argparse
import json
import subprocess
import urllib.error
import urllib.request
from urllib.parse import urlparse
from evidence import summarize, now

ALLOWED_REPO = 'luxedigitalnest/bittensor-observer'


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError('Unexpected connector redirect')


def discover_gateway():
    raw=subprocess.check_output(['sprite-env','connectors','find','github-release-evidence'],timeout=10,text=True)
    data=json.loads(raw)
    if data.get('match')!='connected':
        raise RuntimeError('No connected GitHub gateway; owner review required')
    url=data.get('connector',{}).get('gateway_base_url','')
    parsed=urlparse(url)
    if parsed.scheme!='http' or parsed.netloc!='sprite.internal' or not parsed.path.startswith('/v1/gateway/') or parsed.query or parsed.fragment:
        raise RuntimeError('Unexpected gateway address')
    return url.rstrip('/')


def collect(repo, get):
    if not isinstance(repo, str) or repo.lower() != ALLOWED_REPO:
        raise ValueError('Only the explicitly selected public repository is allowed')
    base='/repos/'+repo
    meta=get(base)
    if meta.get('full_name','').lower()!=repo.lower() or meta.get('private') is not False:
        raise ValueError('Repository identity/public status could not be verified')
    issues=get(base+'/issues?state=open&per_page=30')
    runs=get(base+'/actions/runs?per_page=20')
    return summarize(meta,issues,runs,now())


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo')
    args=parser.parse_args()
    gateway=discover_gateway()
    opener=urllib.request.build_opener(NoRedirect())
    def get(path):
        req=urllib.request.Request(gateway+path,method='GET',headers={'Accept':'application/vnd.github+json','User-Agent':'LDN-Release-Evidence-Concierge/1.0'})
        with opener.open(req,timeout=12) as result:
            if result.status!=200: raise RuntimeError('Connector request did not succeed')
            payload=result.read(1_000_001)
            if len(payload)>1_000_000: raise RuntimeError('Response exceeded safe limit')
            return json.loads(payload)
    print(json.dumps(collect(args.repo,get),indent=2))


if __name__=='__main__':
    main()
