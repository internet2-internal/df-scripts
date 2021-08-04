# GlobalNOC VM Request
```
```

# GlobalNOC VM Install Guide
* Note: Installation is for CentOS 7, x86_64
```
yum-config-manager \
    --add-repo \
    https://download.docker.com/linux/centos/docker-ce.repo
yum install -y docker-ce docker-ce-cli containerd.io
yum update -y
systemctl enable docker
systemctl start docker
```

# Local build
Prerequisites
* Make
* Docker
* curl
* sha256sum

```
make build
```

# Running