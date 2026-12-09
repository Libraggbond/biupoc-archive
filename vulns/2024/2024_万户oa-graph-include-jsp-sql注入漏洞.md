---
title: 万户OA graph_include.jsp SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 万户
product: Wanhu OA
published: '2024-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hj340NJhx8ZHYZvBQ04ROHP_mmVYQdPv7BjhMfZHZC33nk6AXO10KazpDliJanlLAg0iogvIL-_Rv4nIZqszbdXgwo0
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E7%B3%BB%E7%BB%9Fgraph_include.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3055005.html
- https://www.secevery.com/toBugInfo?id=1821791942430859265
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/books/%E4%B8%87%E6%88%B7graph%20include.jsp%20sql%E6%B3%A8%E5%85%A5%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90.html
- https://blog.csdn.net/jd_cx/article/details/148089293
- https://blog.csdn.net/mashiro_hibiki/article/details/143382868
---

# 万户OA graph_include.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hj340NJhx8ZHYZvBQ04ROHP_mmVYQdPv7BjhMfZHZC33nk6AXO10KazpDliJanlLAg0iogvIL-_Rv4nIZqszbdXgwo0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：Wanhu OA
- **收录日期**：2024-08-08
- **PoC 状态**：Not yet public

## 描述

万户OA存在SQL注入漏洞。该漏洞出现在 /defaultroot/platform/report/graphreport/graph_include.jsp 路径中，攻击者可以通过在注入恶意SQL代码来操纵数据库。在成功利用此漏洞后，攻击者不仅可以读取、修改或删除数据库中的敏感数据，还可能进一步获取数据库服务器的系统权限，执行系统命令，从而对整个系统造成更广泛的破坏和控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E7%B3%BB%E7%BB%9Fgraph_include.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3055005.html
- https://www.secevery.com/toBugInfo?id=1821791942430859265
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/books/%E4%B8%87%E6%88%B7graph%20include.jsp%20sql%E6%B3%A8%E5%85%A5%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90.html
- https://blog.csdn.net/jd_cx/article/details/148089293
- https://blog.csdn.net/mashiro_hibiki/article/details/143382868
