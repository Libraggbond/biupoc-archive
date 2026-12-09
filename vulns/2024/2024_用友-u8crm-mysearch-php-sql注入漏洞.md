---
title: 用友-U8CRM mysearch.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8+
published: '2024-11-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V9iro_OXr8BxY7n9tkO1Z_4EnHsP7LmQLVrOSc_Da-MK1LoE-9vt1dtGA0aO-bvDwq_Yrk_Cp3PwzC3G2IZOkmO-
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3relobjreportlist.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-pub-objectview-ID-sqli.html
- https://ddpoc.com/DVB-2024-8496.html
- https://blog.csdn.net/qq_41904294/article/details/144147217
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3setremindtoold.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://itec.tsyzh.edu.cn/info/1005/1091.htm
- https://www.secevery.com/toBugInfo?id=1862102871317463042
- https://www.secevery.com/toBugInfo?id=1857384281234259970
- https://www.cnblogs.com/janepeak/p/18370395
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3eventseteventsetlist.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://cn-sec.com/archives/3491696.html
- https://blog.csdn.net/xc_214/article/details/144052000
- https://www.hws.com/help/tech/1915.html
- https://cn-sec.com/archives/3234745.html
- https://www.cnblogs.com/fengzun/articles/18365219
---

# 用友-U8CRM mysearch.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V9iro_OXr8BxY7n9tkO1Z_4EnHsP7LmQLVrOSc_Da-MK1LoE-9vt1dtGA0aO-bvDwq_Yrk_Cp3PwzC3G2IZOkmO-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8+
- **收录日期**：2024-11-05
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3relobjreportlist.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-pub-objectview-ID-sqli.html
- https://ddpoc.com/DVB-2024-8496.html
- https://blog.csdn.net/qq_41904294/article/details/144147217
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3setremindtoold.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://itec.tsyzh.edu.cn/info/1005/1091.htm
- https://www.secevery.com/toBugInfo?id=1862102871317463042
- https://www.secevery.com/toBugInfo?id=1857384281234259970
- https://www.cnblogs.com/janepeak/p/18370395
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3eventseteventsetlist.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://cn-sec.com/archives/3491696.html
- https://blog.csdn.net/xc_214/article/details/144052000
- https://www.hws.com/help/tech/1915.html
- https://cn-sec.com/archives/3234745.html
- https://www.cnblogs.com/fengzun/articles/18365219
