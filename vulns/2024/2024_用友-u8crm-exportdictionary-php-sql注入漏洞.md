---
title: 用友-U8CRM exportdictionary.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8+
published: '2024-09-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/R22XpZ039Eidq8yYaUWGVhCdvq0zxfFgEQ8itbvfPJX3ApaZpyVEf7rJrQI0PN4aok6_C-Dsf5C-5q4I9-s7j3Zkx8qiGrYWxcHW
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E6%8E%A5%E5%8F%A3exportdictionary.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_45790890/article/details/142184130
- https://www.ddpoc.com/DVB-2024-7966.html
- https://cn-sec.com/archives/3150144.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00101
- https://itec.tsyzh.edu.cn/info/1005/1091.htm
- https://github.com/Sec-Fork/POC-20240918
- https://wiki.tntsec.com/docs/bug/oa/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BU8_%20CRM%E5%AD%98%E5%9C%A8exportdictionary.php%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://github.com/Sec-Fork/POC-20241008/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E6%8E%A5%E5%8F%A3exportdictionary.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 用友-U8CRM exportdictionary.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R22XpZ039Eidq8yYaUWGVhCdvq0zxfFgEQ8itbvfPJX3ApaZpyVEf7rJrQI0PN4aok6_C-Dsf5C-5q4I9-s7j3Zkx8qiGrYWxcHW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8+
- **收录日期**：2024-09-29
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E6%8E%A5%E5%8F%A3exportdictionary.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_45790890/article/details/142184130
- https://www.ddpoc.com/DVB-2024-7966.html
- https://cn-sec.com/archives/3150144.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00101
- https://itec.tsyzh.edu.cn/info/1005/1091.htm
- https://github.com/Sec-Fork/POC-20240918
- https://wiki.tntsec.com/docs/bug/oa/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BU8_%20CRM%E5%AD%98%E5%9C%A8exportdictionary.php%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://github.com/Sec-Fork/POC-20241008/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E6%8E%A5%E5%8F%A3exportdictionary.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
