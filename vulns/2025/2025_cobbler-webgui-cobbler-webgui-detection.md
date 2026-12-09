---
title: 'cobbler-webgui: Cobbler WebGUI Detection'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Cobbler WebGUI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/cobbler-webgui.yaml
biupoc_url: https://poc.biu.life/ti/tMnw3oMKSNHrwwMuTYEjFlZ0Mg1q0kfuTaNJ05DmiBbI6qNF3EUSKc2PH0ZmrnPSC-cwX7xj5qBZOMQ
references:
- https://github.com/projectdiscovery/nuclei-templates/issues/3696
- https://cobbler.readthedocs.io/en/v3.2.3/user-guide/web-interface.html
- https://www.cobblerd.org/cobbler-quickstart-guide/
- https://cobbler.github.io/about.html
- https://cobbler.readthedocs.io/en/latest/user-guide.html
- https://github.com/cobbler/cobbler/wiki/Developer-guide
- https://cobbler.github.io/blog/2022/02/16/cobbler_3.3.1_released.html
- https://www.enterprisenetworkingplanet.com/management/ease-linux-deployments-with-cobbler/
- http://blog.leifmadsen.com/blog/2017/07/12/building-the-virtual-cobbler-deployment/
- https://ycnrg.org/cobbler-on-centos-7-with-nginx-and-https/
---

# cobbler-webgui: Cobbler WebGUI Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tMnw3oMKSNHrwwMuTYEjFlZ0Mg1q0kfuTaNJ05DmiBbI6qNF3EUSKc2PH0ZmrnPSC-cwX7xj5qBZOMQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Cobbler WebGUI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detection of Cobbler WebGUIshodan: http.title:"Cobbler Web Interface"

## PoC

```yaml
id: cobbler-webgui

info:
  name: Cobbler WebGUI Detection
  author: c-sh0
  severity: info
  verified: true
  description: |-
    Detection of Cobbler WebGUI 
    shodan: http.title:"Cobbler Web Interface"
  tags: cobbler,webgui
  created: 2024/04/04

rules:
  r0:
    request:
      method: GET
      path: /cobbler_web
      follow_redirects: true
    expression: response.status == 200 && response.body.bcontains(b'<title>Cobbler Web Interface</title>') && response.body.bcontains(b'/cobbler_webui_content/') && response.body.bcontains(b'/cobbler_web/do_login')
expression: r0()
```

独立文件：[`pocs/2025/2025_cobbler-webgui-cobbler-webgui-detection.yaml`](../../pocs/2025/2025_cobbler-webgui-cobbler-webgui-detection.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/cobbler-webgui.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/3696
- https://cobbler.readthedocs.io/en/v3.2.3/user-guide/web-interface.html
- https://www.cobblerd.org/cobbler-quickstart-guide/
- https://cobbler.github.io/about.html
- https://cobbler.readthedocs.io/en/latest/user-guide.html
- https://github.com/cobbler/cobbler/wiki/Developer-guide
- https://cobbler.github.io/blog/2022/02/16/cobbler_3.3.1_released.html
- https://www.enterprisenetworkingplanet.com/management/ease-linux-deployments-with-cobbler/
- http://blog.leifmadsen.com/blog/2017/07/12/building-the-virtual-cobbler-deployment/
- https://ycnrg.org/cobbler-on-centos-7-with-nginx-and-https/
