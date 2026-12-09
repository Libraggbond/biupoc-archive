---
title: itC 中心管理服务器 /app/uploadFileApp.do 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: itC中心管理服务器
published: '2026-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3xrzYBdWamPP0a_qvL5gbTH4VeVL8lmU9Sf3o-AiLxalXz1vV5wlSEdAufOyenz6evP0vtWNjFzUlNNKtJdJAGCJ2gZPIKJxxqznYv1yasmbhyXfWwWh1580a5r0
references:
- https://www.gm7.org/archives/88348
- https://security.zone.ci/secarticles/wx/489338.html
- https://cn-sec.com/archives/4945610.html
- https://www.gm7.org/archives/34488
- https://cn-sec.com/archives/4491197.html
- https://cn-sec.com/archives/tag/itc%E4%B8%AD%E5%BF%83%E7%AE%A1%E7%90%86%E6%9C%8D%E5%8A%A1%E5%99%A8
- https://security.zone.ci/e/tags/?tagname=itc%E4%B8%AD%E5%BF%83%E7%AE%A1%E7%90%86%E6%9C%8D%E5%8A%A1%E5%99%A8
---

# itC 中心管理服务器 /app/uploadFileApp.do 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3xrzYBdWamPP0a_qvL5gbTH4VeVL8lmU9Sf3o-AiLxalXz1vV5wlSEdAufOyenz6evP0vtWNjFzUlNNKtJdJAGCJ2gZPIKJxxqznYv1yasmbhyXfWwWh1580a5r0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：itC中心管理服务器
- **收录日期**：2026-04-24
- **PoC 状态**：Not yet public

## 描述

itC中心管理服务器是一款企业级综合管理平台,提供人员管理、权限控制、流程审批等核心功能,广泛应用于政府、金融、电信等关键信息基础设施领域。该系统采用J2EE架构,提供Web化管理界面,支持多用户并发访问和分布式部署。itC中心管理服务器 /app/uploadFileApp.do 接口存在任意文件上传漏洞,攻击者可通过构造恶意JSP文件上传并获取服务器权限,造成严重安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/88348
- https://security.zone.ci/secarticles/wx/489338.html
- https://cn-sec.com/archives/4945610.html
- https://www.gm7.org/archives/34488
- https://cn-sec.com/archives/4491197.html
- https://cn-sec.com/archives/tag/itc%E4%B8%AD%E5%BF%83%E7%AE%A1%E7%90%86%E6%9C%8D%E5%8A%A1%E5%99%A8
- https://security.zone.ci/e/tags/?tagname=itc%E4%B8%AD%E5%BF%83%E7%AE%A1%E7%90%86%E6%9C%8D%E5%8A%A1%E5%99%A8
