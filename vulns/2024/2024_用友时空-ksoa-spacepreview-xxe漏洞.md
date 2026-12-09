---
title: 用友时空 KSOA SpacePreview XXE漏洞
cve: ''
severity: 高危
type: XML注入
vendor: 用友
product: KSOA SpacePreview
published: '2024-09-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/54UxFNoEfFmz9YST6kLGtixxo6n4GRQhiBLesw-0yyp8KSkadkrZDwkkUF06crQ4E2ATFlg6lz7FweTUraYJ8-B8_Q
references: []
---

# 用友时空 KSOA SpacePreview XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/54UxFNoEfFmz9YST6kLGtixxo6n4GRQhiBLesw-0yyp8KSkadkrZDwkkUF06crQ4E2ATFlg6lz7FweTUraYJ8-B8_Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML注入
- **影响产品**：KSOA SpacePreview
- **收录日期**：2024-09-19
- **PoC 状态**：Not yet public

## 描述

用友时空 KSOA是一款企业级应用性能管理（APM）软件，旨在为企业提供应用程序的性能监测和管理服务，帮助企业及时识别和解决应用程序的性能问题，提升应用程序的质量和稳定性。com.sksoft.common.portal.SpacePreview接口处存在XML实体注入漏洞，未经身份认证的攻击者可以利用此漏洞读取系统内部敏感文件，获取敏感信息，使系统处于极不安全的状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
