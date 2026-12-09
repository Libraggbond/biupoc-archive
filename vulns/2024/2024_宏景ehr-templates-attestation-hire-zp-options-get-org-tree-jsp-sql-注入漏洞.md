---
title: 宏景eHR /templates/attestation/../../hire/zp_options/get_org_tree.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景eHR
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VaPRmpjQUiY0skc3psbE29nctcZnkWpxszvgkNRzCdDRQozFygZbQWcsAsJPJs0jl4I2gWlD8w1kbbfMRAkJSU6BYWj1nXV6E7HjuqrnE_83xK_fBqjbj8szG3Yi-kMLXhXIgMdU9tGzD9FX
references:
- https://github.com/0day404/HV-2024-POC/blob/main/%E5%AE%8F%E6%99%AFeHR-report_org_collect_tree.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135557652
- https://stack.chaitin.com/poc/detail/3854
- https://blog.csdn.net/wan___she__pi/article/details/137012899
- https://buaq.net/go-194589.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR-report_org_collect_tree.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/54590
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
---

# 宏景eHR /templates/attestation/../../hire/zp_options/get_org_tree.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VaPRmpjQUiY0skc3psbE29nctcZnkWpxszvgkNRzCdDRQozFygZbQWcsAsJPJs0jl4I2gWlD8w1kbbfMRAkJSU6BYWj1nXV6E7HjuqrnE_83xK_fBqjbj8szG3Yi-kMLXhXIgMdU9tGzD9FX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景eHR
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

宏景eHR人力资源管理软件是一款人力资源管理Q与数字化应用相融合，满足动态化、协同化、流程化、战略化需求的软件。宏景eHR /templates/attestation/../../hire/zp_options/get_org_tree.jsp接口处存在SQL注入漏洞，未经过身份认证的远程攻击者可利用此漏洞执行任意SQL指令，从而窃取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/0day404/HV-2024-POC/blob/main/%E5%AE%8F%E6%99%AFeHR-report_org_collect_tree.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135557652
- https://stack.chaitin.com/poc/detail/3854
- https://blog.csdn.net/wan___she__pi/article/details/137012899
- https://buaq.net/go-194589.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR-report_org_collect_tree.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/54590
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
