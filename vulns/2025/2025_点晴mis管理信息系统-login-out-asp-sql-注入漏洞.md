---
title: 点晴MIS管理信息系统 login_out.asp SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 点晴MIS管理信息系统
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jIYWT90XiDkEish5cmOyA91yDEiipyPuLXFYaXNya3bJ_9ImWkMR_hvU_7MMXWKbckEvPQa7vjPM8szOFQgtLDHLOmBJVmHR57jk7KY8bQ_wYXRCuA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%82%B9%E6%99%B4MIS%E7%AE%A1%E7%90%86%E4%BF%A1%E6%81%AF%E7%B3%BB%E7%BB%9F/%E7%82%B9%E6%99%B4MIS%E7%AE%A1%E7%90%86%E4%BF%A1%E6%81%AF%E7%B3%BB%E7%BB%9Flogin_out.asp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://www.gm7.org/archives/65407
- https://zone.ci/secarticles/wx/515051.html
- https://www.ddpoc.com/DVB-2021-2710.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://cn-sec.com/archives/tag/%E7%82%B9%E6%99%B4mis
- https://github.com/hack007x/veil_poc
---

# 点晴MIS管理信息系统 login_out.asp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jIYWT90XiDkEish5cmOyA91yDEiipyPuLXFYaXNya3bJ_9ImWkMR_hvU_7MMXWKbckEvPQa7vjPM8szOFQgtLDHLOmBJVmHR57jk7KY8bQ_wYXRCuA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：点晴MIS管理信息系统
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

点晴MIS管理信息系统是一款企业管理信息系统，广泛应用于企业的日常管理中。该漏洞存在于login_out.asp页面，攻击者可以通过构造恶意的SQL语句注入到数据库中，导致敏感信息泄露、数据篡改或系统控制等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%82%B9%E6%99%B4MIS%E7%AE%A1%E7%90%86%E4%BF%A1%E6%81%AF%E7%B3%BB%E7%BB%9F/%E7%82%B9%E6%99%B4MIS%E7%AE%A1%E7%90%86%E4%BF%A1%E6%81%AF%E7%B3%BB%E7%BB%9Flogin_out.asp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://www.gm7.org/archives/65407
- https://zone.ci/secarticles/wx/515051.html
- https://www.ddpoc.com/DVB-2021-2710.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://cn-sec.com/archives/tag/%E7%82%B9%E6%99%B4mis
- https://github.com/hack007x/veil_poc
