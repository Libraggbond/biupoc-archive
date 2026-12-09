---
title: 飞企互联 FE 业务协作平台 servlet/webchat/attachment/1 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 飞企互联
product: 飞企互联FE业务协作平台
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/02x2u-_tOfJWrcMuWa4Guy9Hm81Ek9CqLwOtIUo2BXaElKuEEELBpRKSc19uhsUUDSEbwp1UVoI-CFqx9hFom9hS6kRZD3UnHQhmJu37KYVjeE5P_FWrHeZSc3d-5hqE_9nN_mebuagF8j8ILA
references:
- https://cn-sec.com/archives/3658830.html
- https://www.ctfiot.com/134146.html
- https://www.ddpoc.com/DVB-2025-10151.html
- https://github.com/zan8in/pocwiki/blob/main/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94_FE_%E4%B8%9A%E5%8A%A1%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E5%8F%82%E6%95%B0%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E_.md
- https://peiqi.wgpsec.org/wiki/webapp/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94%20FE%E4%B8%9A%E5%8A%A1%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%20ShowImageServlet%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cloud.tencent.com/developer/article/2395082
- https://github.com/adysec/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0ProxyServletUti%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# 飞企互联 FE 业务协作平台 servlet/webchat/attachment/1 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/02x2u-_tOfJWrcMuWa4Guy9Hm81Ek9CqLwOtIUo2BXaElKuEEELBpRKSc19uhsUUDSEbwp1UVoI-CFqx9hFom9hS6kRZD3UnHQhmJu37KYVjeE5P_FWrHeZSc3d-5hqE_9nN_mebuagF8j8ILA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：飞企互联FE业务协作平台
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

飞企互联 FE 业务协作平台是一款用于应用开发、运行、管理和维护的信息管理平台。其 servlet/webchat/attachment/1 接口存在任意文件读取漏洞，攻击者可通过该接口读取系统重要文件，导致敏感信息泄露和系统安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3658830.html
- https://www.ctfiot.com/134146.html
- https://www.ddpoc.com/DVB-2025-10151.html
- https://github.com/zan8in/pocwiki/blob/main/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94_FE_%E4%B8%9A%E5%8A%A1%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E5%8F%82%E6%95%B0%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E_.md
- https://peiqi.wgpsec.org/wiki/webapp/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94%20FE%E4%B8%9A%E5%8A%A1%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%20ShowImageServlet%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cloud.tencent.com/developer/article/2395082
- https://github.com/adysec/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0ProxyServletUti%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
