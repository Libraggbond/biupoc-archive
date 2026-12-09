---
title: WordPress LearnPress Plugin handle_params_for_query_courses SQL注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: wordpress
product: WordPress
published: '2024-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cgzTYPw4IBkU9tRv6llHLn_RNxD5Y5ZtdIWRpIDjSSpxraeBaH-5fvFVQTaf7q_4jlLmt9oWMOmHYZhsR5-WSgNnIBioOdyGldOOM4sZEZ8VIf_cw4Q-ar5SZr7HAeW1
references:
- https://www.fortiguard.com/encyclopedia/ips/54591
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:SQL:INJ:WP-LRNPRS-HNDL-QRY.html
- https://autoupdate.ngfw.forcepoint.com/download/dynup/1681-5242-RLNT.html
- https://abrahack.com/posts/learnpress-sqli/
---

# WordPress LearnPress Plugin handle_params_for_query_courses SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cgzTYPw4IBkU9tRv6llHLn_RNxD5Y5ZtdIWRpIDjSSpxraeBaH-5fvFVQTaf7q_4jlLmt9oWMOmHYZhsR5-WSgNnIBioOdyGldOOM4sZEZ8VIf_cw4Q-ar5SZr7HAeW1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：WordPress
- **收录日期**：2024-03-14
- **PoC 状态**：Not yet public

## 描述

WordPress的LearnPress插件中中存在SQL注入漏洞。此漏洞是由于未充分验证用户输入handle_params_for_query_courses()函数的数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.fortiguard.com/encyclopedia/ips/54591
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:SQL:INJ:WP-LRNPRS-HNDL-QRY.html
- https://autoupdate.ngfw.forcepoint.com/download/dynup/1681-5242-RLNT.html
- https://abrahack.com/posts/learnpress-sqli/
