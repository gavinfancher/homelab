### Deploying a new app

the following are the steps to deploy an app on my infra. 

init the local repo and create the first commit
```
git init
git add .
git commit 'init commit'
```

create the remote github repository
```
gh repo create <my-repo> --<viz> --source=. --remote=origin --push
```
- `<my-repo>` = the name of the repo you would like to appear in github
- `<viz>` = can either be `public` or `private`


----

creating the infisical project

1. go into infisical and create a project with the name of your choosing
2. in the production channel, create the variable names that you will need to get the app deployed
3. in the infisical account root, go to access control
4. in machine identities, select the k8s-cluster identity and enable viewer access to the project you just created

----

