---
title: jeewms cgFormBuildController SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: jeewms
product: JeeWMS
published: '2022-12-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JTg_xC6yT45Jj9fFWsh4E9bL6uzhdKC8Skvi0JWN7ShT6TaUNwiuWTZNsqqEiYQCVxDNHrwJjOPHMofw2W1DsvmFJMdS
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgFormBuildController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148209149
- https://www.ddpoc.com/DVB-2025-8801.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-0391
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFKA8
- https://vuldb.com/vuln/291125
- https://axsec.blog.csdn.net/article/details/145478422
- https://cn-sec.com/archives/4619173.html
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-3862
- https://github.com/advisories/GHSA-v2hq-x3jv-7jf8
---

# jeewms cgFormBuildController SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JTg_xC6yT45Jj9fFWsh4E9bL6uzhdKC8Skvi0JWN7ShT6TaUNwiuWTZNsqqEiYQCVxDNHrwJjOPHMofw2W1DsvmFJMdS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：JeeWMS
- **收录日期**：2022-12-14
- **PoC 状态**：Not yet public

## 描述

jeewms是由灵鹿谷科技主导的开源项目，基于JAVA的仓库管理系统（支持自营和第三方），包含PDA端和WEB端。 jeewms存在SQL注入漏洞，攻击者可利用该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgFormBuildController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148209149
- https://www.ddpoc.com/DVB-2025-8801.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-0391
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFKA8
- https://vuldb.com/vuln/291125
- https://axsec.blog.csdn.net/article/details/145478422
- https://cn-sec.com/archives/4619173.html
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-3862
- https://github.com/advisories/GHSA-v2hq-x3jv-7jf8
