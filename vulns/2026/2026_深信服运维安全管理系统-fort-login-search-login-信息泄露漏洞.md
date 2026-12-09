---
title: 深信服运维安全管理系统 /fort/login/search_login 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: 深信服
product: 深信服运维安全管理系统
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/paccfeCMtBIUNDSnLLPXGgfINkKtq2XFXws5QNOCcmnouBpARbTXNc_ii34UvoSVA_BaeOIeBqAxbQKFnYjC1ooLGrzcd1hGviz15CTNTcjT-Fr4Re_TfW8_Rjh_rua3Wh1dPQ
references:
- https://mrxn.net/jswz/sangfor_osm-login-search_login-token-leak.html
- https://www.gm7.org/archives/49112
- https://www.gm7.org/archives/48522
- http://zone.ci/secarticles/wx/505845.html
- https://security.zone.ci/secarticles/wx/506857.html
---

# 深信服运维安全管理系统 /fort/login/search_login 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/paccfeCMtBIUNDSnLLPXGgfINkKtq2XFXws5QNOCcmnouBpARbTXNc_ii34UvoSVA_BaeOIeBqAxbQKFnYjC1ooLGrzcd1hGviz15CTNTcjT-Fr4Re_TfW8_Rjh_rua3Wh1dPQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：深信服运维安全管理系统
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

深信服运维安全管理系统（Sangfor OSM）是深信服科技股份有限公司推出的一款面向企业级用户的运维安全管理平台，提供运维权限管理、操作审计、身份认证等核心功能，广泛应用于政府、金融、能源、医疗等行业。深信服运维安全管理系统 /fort/login/search_login 接口存在信息泄露漏洞，攻击者可获取敏感认证令牌信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sangfor_osm-login-search_login-token-leak.html
- https://www.gm7.org/archives/49112
- https://www.gm7.org/archives/48522
- http://zone.ci/secarticles/wx/505845.html
- https://security.zone.ci/secarticles/wx/506857.html
