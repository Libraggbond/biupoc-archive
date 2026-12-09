---
title: 'dameng-detect: 达梦数据库'
cve: ''
severity: 低危
type: ''
vendor: ''
product: 达梦数据库
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/dameng-detect.yaml
biupoc_url: https://poc.biu.life/ti/EAgM_1xZLP5SLHyTDusTKiJMrlYi1oZnES7ahX937eVYASxeH5bgRpDifHCJ5IMCppskCsCd3g
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/detection/dameng-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://www.dameng.com/
- https://eco.dameng.com/
- https://baike.baidu.com/item/%E8%BE%BE%E6%A2%A6%E6%95%B0%E6%8D%AE%E5%BA%93/10260876
---

# dameng-detect: 达梦数据库

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EAgM_1xZLP5SLHyTDusTKiJMrlYi1oZnES7ahX937eVYASxeH5bgRpDifHCJ5IMCppskCsCd3g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：达梦数据库
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

默认端口 5236 默认密码 达梦数据库默认用户密码SYSDBA:SYSDBAfofa: protocol="dameng"zoomeye: app:"DMSQL"

## PoC

```yaml
id: dameng-detect

info:
  name: 达梦数据库
  author: zan8in
  severity: info
  verified: true
  description: |-
    默认端口 5236 默认密码  达梦数据库默认用户密码SYSDBA:SYSDBA
    fofa: protocol="dameng"
    zoomeye: app:"DMSQL"
  reference:
    - https://www.dameng.com/
  tags: network,db,dameng
  created: 2023/12/22

set:
  host: request.url.domain
  hostname: request.url.host
rules:
  r0:
    request:
      type: tcp
      host: "{{hostname}}"
      data: "00000000c8005100000000000000000000000099000000000000000001020000000000000000000000000000000000000000000000000000000000000000000008000000382e312e312e34390040000000068149bbe004a62fb45552831704c802d4d802b4579cb045b3c6100880725ececf148a7c9205047caccadfef5ff264460d11092a3b483bf9d24382dea1dc43e7"
      data-type: hex
    expression: response.body.bcontains(b'00000000e400') || response.body.bcontains(b'40000000')
  r1:
    request:
      type: tcp
      host: "{{host}}:5236"
      data: "00000000c8005100000000000000000000000099000000000000000001020000000000000000000000000000000000000000000000000000000000000000000008000000382e312e312e34390040000000068149bbe004a62fb45552831704c802d4d802b4579cb045b3c6100880725ececf148a7c9205047caccadfef5ff264460d11092a3b483bf9d24382dea1dc43e7"
      data-type: hex
    expression: response.body.bcontains(b'00000000e400') || response.body.bcontains(b'40000000')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_dameng-detect-达梦数据库.yaml`](../../pocs/2025/2025_dameng-detect-达梦数据库.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/dameng-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/detection/dameng-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://www.dameng.com/
- https://eco.dameng.com/
- https://baike.baidu.com/item/%E8%BE%BE%E6%A2%A6%E6%95%B0%E6%8D%AE%E5%BA%93/10260876
