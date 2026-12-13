# Creating ZIP Files for API Deployments

You can deploy your application via the Amezmo API using an archive file such as ZIP. In this guide, you will
create a ZIP file for [API deployments](../api/deployments/post.md). The specific command allows
the ZIP file to be created without a parent directory.

## Create a ZIP File from the Command Line

This command **includes** hidden files such as `.git`

{title="Create a ZIP including hidden files"}
```bash
    cd my-application;
    zip --recurse-paths ../my-application.zip .
```

## Create a ZIP File from the Command Line Excluding the Git Directory

{title="Create a ZIP excluding the .git directory"}
```bash
    cd my-application;
    zip -x \*.git\* --recurse-paths ../my-application.zip .
```

## See Also
- [Amezmo API Docs](../api/index.md)
