---
title: 关于NC系统oacoSchedulerEvents接口sql注入漏洞和oacofile接口任意文件读取漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: NC系统
published: '2025-06-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yXDlaafcDAkhm_mkTT-sc9SYi_-vWsxjNcnukJUWAWs6FWkIWhwHv7Dc7ovyDoMg-WYkAlnT8F3EHRR1TRStdqHQXbiwQx1yQZOSrZySmy4EeZKwgN2769RMApIrLhZzlCG8gWn4Q0dV7GBz2CvhqXzEdYHNYu9AdNPhzmy_vYlYOg
references:
- https://www.ufida168.com/case_detail/4199.html
- https://github.com/admin772/POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-oacoSchedulerEvents%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-isAgentLimit-agent-sqli.html
- https://www.ddpoc.com/DVB-2024-7275.html
- https://cn-sec.com/archives/2842812.html
---

# 关于NC系统oacoSchedulerEvents接口sql注入漏洞和oacofile接口任意文件读取漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yXDlaafcDAkhm_mkTT-sc9SYi_-vWsxjNcnukJUWAWs6FWkIWhwHv7Dc7ovyDoMg-WYkAlnT8F3EHRR1TRStdqHQXbiwQx1yQZOSrZySmy4EeZKwgN2769RMApIrLhZzlCG8gWn4Q0dV7GBz2CvhqXzEdYHNYu9AdNPhzmy_vYlYOg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：NC系统
- **收录日期**：2025-06-26
- **PoC 状态**：Not yet public

## 描述

NC系统的/portal/pt/oacoSchedulerEvents/isAgentLimit的参数pk_flowagent、<span style="color: rgba(0, 0, 0, 0.65);">event_id</span>存在SQL注入漏洞及oacofile接口存在任意文件读取漏洞，可能窃取服务器敏感信息。<br>

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/4199.html
- https://github.com/admin772/POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-oacoSchedulerEvents%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-isAgentLimit-agent-sqli.html
- https://www.ddpoc.com/DVB-2024-7275.html
- https://cn-sec.com/archives/2842812.html
