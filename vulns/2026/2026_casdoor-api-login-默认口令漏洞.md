---
title: Casdoor /api/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: Casdoor
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jYZVYE50gRauC8Ymtp6IeYIcJxXlUuPHurKLNJUblS63VV2hCc542-lSJ1NBk3gDo-iiJQRArNi_Te3te_Br0A
references:
- https://pentest-tools.com/vulnerabilities-exploits/casdoor-default-admin-credentials_29072
- https://github.com/casdoor/casdoor/discussions/3440
- https://github.com/lobehub/lobehub/issues/10889
- https://www.exploit-db.com/exploits/51961
---

# Casdoor /api/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jYZVYE50gRauC8Ymtp6IeYIcJxXlUuPHurKLNJUblS63VV2hCc542-lSJ1NBk3gDo-iiJQRArNi_Te3te_Br0A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：Casdoor
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

Casdoor是一个基于Go语言开发的开源身份和访问管理平台，提供用户认证、单点登录和权限管理等功能。该平台在默认安装后，其内置的组织下的管理员账户（admin）使用默认且极弱的密码（123），且该账户未在首次登录时强制要求修改。攻击者利用此默认凭据，无需任何前置授权即可直接登录系统后台，获取对组织、用户、应用和OAuth提供商等核心资源的完全管理权限，进而可能导致整个身份认证体系被接管或用户敏感数据泄露。鉴于该漏洞利用门槛极低且危害严重，建议所有部署Casdoor的组织立即检查并修改默认管理员密码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/casdoor-default-admin-credentials_29072
- https://github.com/casdoor/casdoor/discussions/3440
- https://github.com/lobehub/lobehub/issues/10889
- https://www.exploit-db.com/exploits/51961
