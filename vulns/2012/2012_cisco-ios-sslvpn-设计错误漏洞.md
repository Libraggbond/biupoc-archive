---
title: Cisco IOS SSLVPN 设计错误漏洞
cve: ''
severity: 低危
type: 未授权访问
vendor: cisco
product: Cisco IOS
published: '2012-09-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xEZBCdUVNwdw_IU0v7BMMO0c2EwoW7MB-3YXWFLlsm9oeP2a3OALspDESBl_8xMr5aai3gzEPp_zJITov8Y
references:
- https://stack.chaitin.com/vuldb/detail/03df4531-b3b1-41a9-9d1f-5cc206a9767f
---

# Cisco IOS SSLVPN 设计错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xEZBCdUVNwdw_IU0v7BMMO0c2EwoW7MB-3YXWFLlsm9oeP2a3OALspDESBl_8xMr5aai3gzEPp_zJITov8Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：未授权访问
- **影响产品**：Cisco IOS
- **收录日期**：2012-09-16
- **PoC 状态**：Not yet public

## 描述

Cisco IOS是美国思科（Cisco）公司为其网络设备开发的操作系统。 Cisco IOS 15.1和15.2版本中的SSLVPN实现上存在漏洞，该漏洞源于启用DTLS时，未正确处理某些出站ACL配置。远程认证用户可利用该漏洞通过涉及PPP over ATM （PPPoA）接口的会话导致拒绝服务（设备崩溃）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/03df4531-b3b1-41a9-9d1f-5cc206a9767f
