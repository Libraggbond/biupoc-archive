---
title: 金和OA TaskCreate.aspx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金和
product: 金和OA
published: '2025-08-11 10:57:09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CJaPupXjulC4GFyB_hW8QcGDEOzKk71kr4qy1dDCPtFt3Z8ETpKz2lWdUWsOrOyVBlzqY1w9KbtxbcF2-OHuMwI
references:
- https://mrxn.net/jswz/jhsoft-TaskCreate-sqli.html
- https://cn-sec.com/archives/4338529.html
- https://www.ddpoc.com/DVB-2025-9870.html
- https://mis.clicksun.com.cn/mis/bbs/showapp.asp?id=32914
- https://mp.weixin.qq.com/s?__biz=Mzk5MDYxODcwMA==&mid=2247484086&idx=1&sn=a20516e04e0e843669a9485a1c0c564f
- https://mrxn.net/tag/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/page/13
- https://www.libaisec.com/tools/rssloudong/
- https://mis.clicksun.com.cn/mis/bbs/topiclist_mb.asp?topage=30&bd=3&action=
---

# 金和OA TaskCreate.aspx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CJaPupXjulC4GFyB_hW8QcGDEOzKk71kr4qy1dDCPtFt3Z8ETpKz2lWdUWsOrOyVBlzqY1w9KbtxbcF2-OHuMwI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金和OA
- **收录日期**：2025-08-11 10:57:09
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/jhsoft-TaskCreate-sqli.html
- https://cn-sec.com/archives/4338529.html
- https://www.ddpoc.com/DVB-2025-9870.html
- https://mis.clicksun.com.cn/mis/bbs/showapp.asp?id=32914
- https://mp.weixin.qq.com/s?__biz=Mzk5MDYxODcwMA==&mid=2247484086&idx=1&sn=a20516e04e0e843669a9485a1c0c564f
- https://mrxn.net/tag/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/page/13
- https://www.libaisec.com/tools/rssloudong/
- https://mis.clicksun.com.cn/mis/bbs/topiclist_mb.asp?topage=30&bd=3&action=
