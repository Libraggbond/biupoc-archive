---
title: 万户OA DocumentEdit_add.jsp SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 万户
product: 万户OA
published: '2025-03-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AQnbvlJqUTJzD9at4mYbX_a7yTH9Zrd7WotHgmUQ7xnjGh9wcztkjUrZdt1YXOSOTtw9BbpB-jN13FJOtOjnTWh0OxrKBg
references:
- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7%20ezOFFICE%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2023-5168.html
- https://cn-sec.com/archives/2149995.html
- https://cn-sec.com/archives/2142095.html
- https://github.com/ibaiw/2024Hvv/blob/main/%E4%B8%87%E6%88%B7OA%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148089293
---

# 万户OA DocumentEdit_add.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AQnbvlJqUTJzD9at4mYbX_a7yTH9Zrd7WotHgmUQ7xnjGh9wcztkjUrZdt1YXOSOTtw9BbpB-jN13FJOtOjnTWh0OxrKBg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万户OA
- **收录日期**：2025-03-06
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7%20ezOFFICE%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2023-5168.html
- https://cn-sec.com/archives/2149995.html
- https://cn-sec.com/archives/2142095.html
- https://github.com/ibaiw/2024Hvv/blob/main/%E4%B8%87%E6%88%B7OA%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148089293
