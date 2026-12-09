---
title: 天地伟业Easy7 Easy7/rest/gis/exportGisObj 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 天地伟业
product: 天地伟业Easy7
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QYHbEQS-6E8TZwEnHDXhwmQ5lzmawnS4a7w7lqBaGTPy8_apco8FzwuQ-rRMGg46z73zuh2jZgoyGjdd0jU_ppMRYe_9p8IJXlsF4wbuLEssndnvrDZJWg
references:
- https://mrxn.net/jswz/easy7-gis-exportGisObj-file-read.html
- https://www.ddpoc.com/DVB-2025-10266.html
- https://www.gm7.org/archives/42323
- https://zone.ci/secarticles/wx/497700.html
- https://www.wlaqsys.com/archives/12675
---

# 天地伟业Easy7 Easy7/rest/gis/exportGisObj 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QYHbEQS-6E8TZwEnHDXhwmQ5lzmawnS4a7w7lqBaGTPy8_apco8FzwuQ-rRMGg46z73zuh2jZgoyGjdd0jU_ppMRYe_9p8IJXlsF4wbuLEssndnvrDZJWg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：天地伟业Easy7
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

天地伟业Easy7是一款广泛应用于安防监控领域的产品。该漏洞存在于/Easy7/rest/gis/exportGisObj路径中，攻击者通过构造恶意路径参数（如/../../../../../../../../etc/passwd）可读取服务器上的任意文件，可能导致敏感信息泄露（如系统配置文件、用户凭证等）。由于天地伟业产品多用于关键基础设施领域，若存在公网暴露实例，可能带来严重的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/easy7-gis-exportGisObj-file-read.html
- https://www.ddpoc.com/DVB-2025-10266.html
- https://www.gm7.org/archives/42323
- https://zone.ci/secarticles/wx/497700.html
- https://www.wlaqsys.com/archives/12675
