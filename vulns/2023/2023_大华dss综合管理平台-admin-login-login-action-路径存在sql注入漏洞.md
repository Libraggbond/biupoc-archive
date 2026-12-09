---
title: 大华DSS综合管理平台 /admin/login_login.action 路径存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 大华
product: 大华DSS综合管理平台
published: '2023-10-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6mc0JMF9Tjkzhk7rh4391v8cZweQgX0JQtMkBUNRm6_0Hi43j-cpfW4yrAu4JkT1C2ecCSo2sho7I-dShUvdoTIdP6WsZG7ZNUWVmtn5q6NEcu74Xb998dKkEi900Epx1xXp4GO5WKdjMQ
references:
- https://cn-sec.com/archives/2849819.html
- https://cn-sec.com/archives/2302641.html
- https://nebula.wiki/%E6%BC%8F%E6%B4%9E%E5%BA%93/AC/%E5%A4%A7%E5%8D%8E
- https://xxhglzx.ayit.edu.cn/info/1019/1261.htm
- https://www.cnblogs.com/priv/p/19296978
---

# 大华DSS综合管理平台 /admin/login_login.action 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6mc0JMF9Tjkzhk7rh4391v8cZweQgX0JQtMkBUNRm6_0Hi43j-cpfW4yrAu4JkT1C2ecCSo2sho7I-dShUvdoTIdP6WsZG7ZNUWVmtn5q6NEcu74Xb998dKkEi900Epx1xXp4GO5WKdjMQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：大华DSS综合管理平台
- **收录日期**：2023-10-17
- **PoC 状态**：Not yet public

## 描述

大华DSS login_login.action 存在SQL注入漏洞，攻击者可利用该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2849819.html
- https://cn-sec.com/archives/2302641.html
- https://nebula.wiki/%E6%BC%8F%E6%B4%9E%E5%BA%93/AC/%E5%A4%A7%E5%8D%8E
- https://xxhglzx.ayit.edu.cn/info/1019/1261.htm
- https://www.cnblogs.com/priv/p/19296978
