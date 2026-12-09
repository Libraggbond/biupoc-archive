---
title: X.Org libXxf86dga 多个远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: X.Org libXxf86dga
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Er3HVe7D_s0U5lYfF756exmwF37hGk9H59B8UGBOz6PrHl5d7q1i7JKYWJVnAoFXOg1FWyNGKpgT9L6ltRsEelIPhRgy3UAhCPQO
references:
- https://cve.imfht.com/detail/CVE-2013-2000
- https://cve.imfht.com/detail/CVE-2013-1991
- http://202.112.51.190:8080/vulns?related=VHN-61999
- http://202.112.51.190:8080/vulns/3?related=VHN-62003
- https://cve.imfht.com/detail/CVE-2013-2000?lang=en
---

# X.Org libXxf86dga 多个远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Er3HVe7D_s0U5lYfF756exmwF37hGk9H59B8UGBOz6PrHl5d7q1i7JKYWJVnAoFXOg1FWyNGKpgT9L6ltRsEelIPhRgy3UAhCPQO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：X.Org libXxf86dga
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

libXxf86dga是X.Org软件基金会运作的一个XFree86-DGA扩展专属的客户端库。 X.org libXxf86dga 1.1.3以及更早版本中存在多个缓冲区溢出漏洞。具有X servers权限的攻击者可通过向XDGAQueryModes和XDGASetMode函数发送特制的长度值或索引值，从而利用该漏洞导致拒绝服务（崩溃）亦有可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2013-2000
- https://cve.imfht.com/detail/CVE-2013-1991
- http://202.112.51.190:8080/vulns?related=VHN-61999
- http://202.112.51.190:8080/vulns/3?related=VHN-62003
- https://cve.imfht.com/detail/CVE-2013-2000?lang=en
