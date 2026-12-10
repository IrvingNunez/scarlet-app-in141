## GitHub sign-in

GitHub sign-in uses django-allauth. Create a GitHub OAuth App with a callback URL of
`http://localhost:8000/accounts/github/login/callback/` for local development. Set
`GITHUB_CLIENT_ID` and `GITHUB_CLIENT_SECRET` in the environment. The production OAuth
App must use the deployed site's matching HTTPS callback URL. Install dependencies with
`pip install -r requirements.txt` before starting the Django server.
