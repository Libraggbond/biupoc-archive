---
title: 蓝凌OA /sys/webservice/thirdImSyncForKKWebService 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 蓝凌
product: 蓝凌OA
published: '2024-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_LTlqo3vhnlmTXV33_Np062HeeTOBlL4wzIk6aA66KJ3cJxSrbODvSgefzgW1SG1ucm26aZYNPUqXZmG3IgWwHjW7GpzPBcXbKoelEtUpPaUNlfwd5-tqQ3Cpsc
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3thirdImSyncForKKWebService%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/Domren/articles/18748385
- https://www.secevery.com/toBugInfo?id=1868489949815029761
- https://cn-sec.com/archives/3603227.html
- https://cn-sec.com/archives/3524591.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.md
- https://cn-sec.com/archives/3541697.html
---

# 蓝凌OA /sys/webservice/thirdImSyncForKKWebService 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_LTlqo3vhnlmTXV33_Np062HeeTOBlL4wzIk6aA66KJ3cJxSrbODvSgefzgW1SG1ucm26aZYNPUqXZmG3IgWwHjW7GpzPBcXbKoelEtUpPaUNlfwd5-tqQ3Cpsc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：蓝凌OA
- **收录日期**：2024-12-27
- **PoC 状态**：Not yet public

## 描述

蓝凌OA 是由深圳市蓝凌软件股份有限公司开发的一款数字化办公系统，广泛应用于大中型企业。蓝凌OA /sys/webservice/thirdImSyncForKKWebService 接口存在任意文件读取漏洞，攻击者可以利用该漏洞未经身份验证地读取系统重要文件（如数据库配置文件、系统配置文件等），从而导致敏感信息泄露，进一步威胁系统安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3thirdImSyncForKKWebService%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/Domren/articles/18748385
- https://www.secevery.com/toBugInfo?id=1868489949815029761
- https://cn-sec.com/archives/3603227.html
- https://cn-sec.com/archives/3524591.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.md
- https://cn-sec.com/archives/3541697.html
