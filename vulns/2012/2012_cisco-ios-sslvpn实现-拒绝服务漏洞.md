---
title: Cisco IOS SSLVPN实现 拒绝服务漏洞
cve: ''
severity: 低危
type: 未授权访问
vendor: cisco
product: Cisco IOS
published: '2012-09-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0vKNJTrOm8mYeipbqE0Y8uZMzdkSezFAPGiJTN62BEC-CrzGrGzVYpz8kinE5vOv4ynGDfxRyvYwO1P2mJglot2l260
references:
- https://stack.chaitin.com/vuldb/detail/c91da8ee-f1e5-4a00-a64b-3051b4e7c537
---

# Cisco IOS SSLVPN实现 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0vKNJTrOm8mYeipbqE0Y8uZMzdkSezFAPGiJTN62BEC-CrzGrGzVYpz8kinE5vOv4ynGDfxRyvYwO1P2mJglot2l260) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：未授权访问
- **影响产品**：Cisco IOS
- **收录日期**：2012-09-16
- **PoC 状态**：Not yet public

## 描述

Cisco IOS是美国思科（Cisco）公司为其网络设备开发的操作系统。 Cisco IOS 12.4、15.0、15.1和15.2版本中的SSLVPN实现上存在漏洞，该漏洞源于未启用DTLS时，不能正确处理某些出站ACL配置。远程认证用户可利用该漏洞通过涉及PPP over ATM（PPPoA）接口的会话导致拒绝服务（设备崩溃）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/c91da8ee-f1e5-4a00-a64b-3051b4e7c537
