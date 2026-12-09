---
title: 堡塔云WAF clear_cache 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: WAF
published: '2024-02-17 13:52:18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ePqaFgkyRAr7DdetasL6Lq87kE4B5puRB9SCO8K3e6gXTK9NWKJsAuOAkGIDYuJLLtYWcPND1T_aTe0J35rl6JDvaBdQcDEuk_Y8bw
references:
- https://www.bt.cn/new/aawaf.html
- https://www.bt.cn/bbs/thread-119781-1-1.html
- https://blog.csdn.net/linux8/article/details/135848400
- https://www.bt.cn/new/btwaf.html
- https://vps.pc6a.com/7674.html
---

# 堡塔云WAF clear_cache 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ePqaFgkyRAr7DdetasL6Lq87kE4B5puRB9SCO8K3e6gXTK9NWKJsAuOAkGIDYuJLLtYWcPND1T_aTe0J35rl6JDvaBdQcDEuk_Y8bw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：WAF
- **收录日期**：2024-02-17 13:52:18
- **PoC 状态**：Not yet public

## 描述

堡塔云WAF clear_cache 接口 site_id 参数存在远程命令执行漏洞，攻击者可利用此漏洞获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.bt.cn/new/aawaf.html
- https://www.bt.cn/bbs/thread-119781-1-1.html
- https://blog.csdn.net/linux8/article/details/135848400
- https://www.bt.cn/new/btwaf.html
- https://vps.pc6a.com/7674.html
