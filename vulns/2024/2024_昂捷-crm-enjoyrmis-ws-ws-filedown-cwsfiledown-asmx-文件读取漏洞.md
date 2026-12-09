---
title: 昂捷 CRM /EnjoyRMIS_WS/WS/FileDown/cwsfiledown.asmx 文件读取漏洞
cve: ''
severity: 严重
type: 文件读取
vendor: ''
product: 昂捷CRM
published: '2024-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mFYZm-ZRu6m1sJrsm7aokauUqH4bf8cBVmM1rkJdnuh2YXMWCXm3kpuzpmJ2cNVOpdRFva0w51xU17gLPCzcfhx81sLEXg8PHfOWyn8_Jh5PiIPARs_3vrANkQBWZA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%82%E6%8D%B7ERP/%E6%98%82%E6%8D%B7CRM%E7%B3%BB%E7%BB%9Fcwsfiledown.asmx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.gm7.org/archives/27711
- https://security.zone.ci/secarticles/wx/483953.html
- https://www.secevery.com/toBugInfo?id=1861362985740320770
- https://www.ddpoc.com/DVB-2024-8611.html
- https://cn-sec.com/archives/tag/cwsfiledown-asmx
- https://axsec.blog.csdn.net/article/details/144088323
- https://ddpoc.com/DVB-2024-8505.html
---

# 昂捷 CRM /EnjoyRMIS_WS/WS/FileDown/cwsfiledown.asmx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mFYZm-ZRu6m1sJrsm7aokauUqH4bf8cBVmM1rkJdnuh2YXMWCXm3kpuzpmJ2cNVOpdRFva0w51xU17gLPCzcfhx81sLEXg8PHfOWyn8_Jh5PiIPARs_3vrANkQBWZA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件读取
- **影响产品**：昂捷CRM
- **收录日期**：2024-12-06
- **PoC 状态**：Not yet public

## 描述

昂捷CRM的cwsfiledown.asmx接口的DownFileBytes实例存在任意文件读取漏洞。未经身份验证的攻击者可以通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件），导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%82%E6%8D%B7ERP/%E6%98%82%E6%8D%B7CRM%E7%B3%BB%E7%BB%9Fcwsfiledown.asmx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.gm7.org/archives/27711
- https://security.zone.ci/secarticles/wx/483953.html
- https://www.secevery.com/toBugInfo?id=1861362985740320770
- https://www.ddpoc.com/DVB-2024-8611.html
- https://cn-sec.com/archives/tag/cwsfiledown-asmx
- https://axsec.blog.csdn.net/article/details/144088323
- https://ddpoc.com/DVB-2024-8505.html
