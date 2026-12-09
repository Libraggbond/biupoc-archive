---
title: 'docker-api-unauthorized-rce: docker api未授权访问rce'
cve: ''
severity: 高危
type: ''
vendor: ''
product: docker-api
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/docker-api-unauthorized-rce.yaml
biupoc_url: https://poc.biu.life/ti/KZh7gpZbWeiilXxbofEe7dW7W3isfckDNlwhfH3o7A3B2oDAjTMZalswEc4eTccdA-r6FvxbX7mB4Fyh9e9-PYivB7m4PY6zJB2wSNA
references:
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.zh-cn.md
- https://blog.csdn.net/qq_59350385/article/details/125485446
- https://cloud.tencent.com/developer/article/2148882
- https://zone.huoxian.cn/d/1165-docker-api-2375
- https://juejin.cn/post/7022625487398633502
- https://zhuanlan.zhihu.com/p/472638410
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cloud/Docker-daemon-api-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E-RCE.md
- https://cn-sec.com/archives/3010886.html
- https://www.cnblogs.com/zpchcbd/p/17826505.html
- https://tttang.com/archive/357/
- https://blog.nsfocus.net/docker-remote-api-unauthorized-access-vulnerability/
- https://wiki.teamssix.com/cloudnative/docker/docker-remote-api-unauth-escape
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.md
- https://github.com/G0mini/Jmc_Tools
---

# docker-api-unauthorized-rce: docker api未授权访问rce

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KZh7gpZbWeiilXxbofEe7dW7W3isfckDNlwhfH3o7A3B2oDAjTMZalswEc4eTccdA-r6FvxbX7mB4Fyh9e9-PYivB7m4PY6zJB2wSNA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：docker-api
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

docker api未授权访问rcefofa: port=2375 && protocol=="docker"

## PoC

```yaml
id: docker-api-unauthorized-rce

info:
  name: docker api未授权访问rce
  author: j4ckzh0u
  severity: critical
  description: |-
    docker api未授权访问rce
    fofa: port=2375 && protocol=="docker"
  reference:
    - https://github.com/vulhub/vulhub/tree/master/docker/unauthorized-rce
  tags: docker,rce
  created: 2023/08/13

rules:
  r0:
    request:
      method: GET
      path: /info
    expression: response.status == 200 && response.content_type.contains("json") && response.body.bcontains(b"KernelVersion") && response.body.bcontains(b"RegistryConfig") && response.body.bcontains(b"DockerRootDir")
expression: r0()
```

独立文件：[`pocs/2025/2025_docker-api-unauthorized-rce-docker-api未授权访问rce.yaml`](../../pocs/2025/2025_docker-api-unauthorized-rce-docker-api未授权访问rce.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/docker-api-unauthorized-rce.yaml
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.zh-cn.md
- https://blog.csdn.net/qq_59350385/article/details/125485446
- https://cloud.tencent.com/developer/article/2148882
- https://zone.huoxian.cn/d/1165-docker-api-2375
- https://juejin.cn/post/7022625487398633502
- https://zhuanlan.zhihu.com/p/472638410
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cloud/Docker-daemon-api-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E-RCE.md
- https://cn-sec.com/archives/3010886.html
- https://www.cnblogs.com/zpchcbd/p/17826505.html
- https://tttang.com/archive/357/
- https://blog.nsfocus.net/docker-remote-api-unauthorized-access-vulnerability/
- https://wiki.teamssix.com/cloudnative/docker/docker-remote-api-unauth-escape
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.md
- https://github.com/G0mini/Jmc_Tools
