---
title: 'docker-remote-api: Docker Remote API'
cve: ''
severity: 高危
type: ''
vendor: ''
product: docker-remote-api
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/docker-remote-api.yaml
biupoc_url: https://poc.biu.life/ti/vp_os5kIbLZ7FRSymVg5OxraXI5ctBZvX-eh_8udlSw_neUOBt-bJiJpAhSX1HkUJ4UmO-M
references:
- https://docs.docker.com/engine/daemon/remote-access/
- https://docs.docker.com/reference/api/engine/
- https://www.npmjs.com/package/docker-remote-api
- https://github.com/kekru/docker-remote-api-tls
- https://www.youtube.com/watch?v=DWQvls6eXm4
- https://stackoverflow.com/questions/40398321/how-to-enable-the-docker-remote-api-on-windows
- https://pitstop.manageengine.com/portal/en/kb/articles/how-to-enable-docker-remote-api-on-docker-host
- https://medium.com/@leroyleowdev/enabling-remote-access-to-the-docker-daemon-6303d69d99b4
- https://github.com/docker-client/docker-remote-api
- https://test-dockerrr.readthedocs.io/en/latest/reference/api/docker_remote_api/
- https://hub.docker.com/r/jarkt/docker-remote-api
- https://gist.github.com/kekru/974e40bb1cd4b947a53cca5ba4b0bbe5
---

# docker-remote-api: Docker Remote API

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vp_os5kIbLZ7FRSymVg5OxraXI5ctBZvX-eh_8udlSw_neUOBt-bJiJpAhSX1HkUJ4UmO-M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：docker-remote-api
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: port="2375" && server="docker"

## PoC

```yaml
id: docker-remote-api

info:
  name: Docker Remote API
  author: zan8in
  severity: critical
  description: |-
    fofa: port="2375" && server="docker"
  tags: docker,remote,enum
  created: 2023/05/16

rules:
  r0:
    request:
      method: GET
      path: /version
    expression: response.status == 200 && response.body.bcontains(b'KernelVersion') && response.body.bcontains(b'BuildTime') && response.content_type.contains("application/json")
  r1:
    request:
      method: GET
      path: /containers/json
    expression: response.status == 200 && response.content_type.contains("application/json")
expression: r0() && r1()
```

独立文件：[`pocs/2025/2025_docker-remote-api-docker-remote-api.yaml`](../../pocs/2025/2025_docker-remote-api-docker-remote-api.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/docker-remote-api.yaml
- https://docs.docker.com/engine/daemon/remote-access/
- https://docs.docker.com/reference/api/engine/
- https://www.npmjs.com/package/docker-remote-api
- https://github.com/kekru/docker-remote-api-tls
- https://www.youtube.com/watch?v=DWQvls6eXm4
- https://stackoverflow.com/questions/40398321/how-to-enable-the-docker-remote-api-on-windows
- https://pitstop.manageengine.com/portal/en/kb/articles/how-to-enable-docker-remote-api-on-docker-host
- https://medium.com/@leroyleowdev/enabling-remote-access-to-the-docker-daemon-6303d69d99b4
- https://github.com/docker-client/docker-remote-api
- https://test-dockerrr.readthedocs.io/en/latest/reference/api/docker_remote_api/
- https://hub.docker.com/r/jarkt/docker-remote-api
- https://gist.github.com/kekru/974e40bb1cd4b947a53cca5ba4b0bbe5
