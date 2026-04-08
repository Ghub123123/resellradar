# eBay Marketplace Account Deletion Endpoint

This tiny Flask service exists only to satisfy eBay's Marketplace Account Deletion subscription requirement for a Production keyset.

## What it does
- `GET /ebay/deletion` responds to eBay's challenge verification request
- `POST /ebay/deletion` acknowledges deletion notifications with HTTP 204
- `GET /` returns a simple health check

## Environment variables
- `EBAY_VERIFICATION_TOKEN` = the same token you will paste into the eBay developer page
- `EBAY_ENDPOINT_URL` = the final public HTTPS URL for `/ebay/deletion`

## Local run
```bash
pip install -r requirements.txt
export EBAY_VERIFICATION_TOKEN='replace_me'
export EBAY_ENDPOINT_URL='https://example.com/ebay/deletion'
python app.py
```

## Render deploy
This folder includes `render.yaml`. Push it to a GitHub repo, then create a new Blueprint or Web Service on Render.

After Render gives you the public URL, set:
- `EBAY_VERIFICATION_TOKEN`
- `EBAY_ENDPOINT_URL`

and redeploy.


Note: Render provides the `PORT` environment variable to web services.
