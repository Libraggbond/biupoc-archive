---
title: 华天软件 Inforcenter PLM /Base/BaseHandler.ashx 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 华天软件Inforcenter PLM
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Nhp_yyOD2R5xtkXDaoLLF_EPzxM8TTuhkWOvzDmcRT5t3NTWGDWbMt4oxnoWnfTJWvElCvFWwI4ua-NgajHhlYs_4Fs3hgna783l5BIJgdMsTZq1xwTpu4Cjj0k
references:
- https://www.ddpoc.com/DVB-2024-5866.html
- https://github.com/kk12-30/2025hvv
- https://avd.aliyun.com/detail?id=AVD-2026-5261
- https://blog.csdn.net/r2s3t4/article/details/155040719
- https://cn-sec.com/archives/4517741.html
- https://cve.imfht.com/detail/CVE-2026-5261
- https://hzon.com/securityStudies/safety/85960037418868737.html
---

# 华天软件 Inforcenter PLM /Base/BaseHandler.ashx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Nhp_yyOD2R5xtkXDaoLLF_EPzxM8TTuhkWOvzDmcRT5t3NTWGDWbMt4oxnoWnfTJWvElCvFWwI4ua-NgajHhlYs_4Fs3hgna783l5BIJgdMsTZq1xwTpu4Cjj0k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：华天软件Inforcenter PLM
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

华天软件 Inforcenter PLM 系统的 Base/BaseHandler.ashx 接口存在文件读取漏洞，攻击者可通过构造 type=downloadFile 的请求，利用 fileName 参数传入路径遍历字符（../../），读取服务器上的敏感文件（如系统配置文件、数据库凭证等）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-5866.html
- https://github.com/kk12-30/2025hvv
- https://avd.aliyun.com/detail?id=AVD-2026-5261
- https://blog.csdn.net/r2s3t4/article/details/155040719
- https://cn-sec.com/archives/4517741.html
- https://cve.imfht.com/detail/CVE-2026-5261
- https://hzon.com/securityStudies/safety/85960037418868737.html
