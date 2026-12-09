---
title: Netmizer流量管理系统 search.php 命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Netmizer
published: '2025-05-20 17:28:51'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XxlnRqNq0PRKLEyAI74UXo0CJnFg1ruL7R2MZwdYPwa_imHWMg_e9wZMqCUidKuwXvFumTBuY8rjwLeSxVA6dH5HpJKC9Te4-5UJL9BNUhwQhsY
references:
- https://mrxn.net/jswz/netmizer-search-search-appname-rce.html
- https://mrxn.net/jswz/netmizer-search-qq-start-rce.html
- https://mrxn.net/jswz/netmizer-data-search-position-nodeid-rce.html
- https://mrxn.net/jswz/netmizer-search-troubleip-appname-rce.html
- https://mrxn.net/jswz/netmizer-search-mail-nodeid-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/3957219.html
- https://sxksec.cn/2025/05/08/lou-dong-zhi-shi-ku/netmizer-ri-zhi-guan-li-xi-tong-cmd-cun-zai-ming-ling-zhi-lou-dong/
- https://www.saury.net/poc-navigation
---

# Netmizer流量管理系统 search.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XxlnRqNq0PRKLEyAI74UXo0CJnFg1ruL7R2MZwdYPwa_imHWMg_e9wZMqCUidKuwXvFumTBuY8rjwLeSxVA6dH5HpJKC9Te4-5UJL9BNUhwQhsY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Netmizer
- **收录日期**：2025-05-20 17:28:51
- **PoC 状态**：Not yet public

## 描述

命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/netmizer-search-search-appname-rce.html
- https://mrxn.net/jswz/netmizer-search-qq-start-rce.html
- https://mrxn.net/jswz/netmizer-data-search-position-nodeid-rce.html
- https://mrxn.net/jswz/netmizer-search-troubleip-appname-rce.html
- https://mrxn.net/jswz/netmizer-search-mail-nodeid-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/3957219.html
- https://sxksec.cn/2025/05/08/lou-dong-zhi-shi-ku/netmizer-ri-zhi-guan-li-xi-tong-cmd-cun-zai-ming-ling-zhi-lou-dong/
- https://www.saury.net/poc-navigation
