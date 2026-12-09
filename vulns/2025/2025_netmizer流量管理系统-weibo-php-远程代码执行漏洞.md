---
title: Netmizer流量管理系统 weibo.php 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: NetMizer流量管理系统
published: '2025-05-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Es8_KKUr58pKtB8OgGjztuR1WHhCb3qgXYFXEFf9kMKsavb-sGHXR2GAfBMsuoITBGYXBcI0jeEdjbvspEU0gQaQMt1lGehGsxSUakhNKyQMWdXzlBfT7w
references:
- https://mrxn.net/jswz/netmizer-search-weibo-nodeid-rce.html
- https://blog.csdn.net/2301_81383433/article/details/146515867
- https://mrxn.net/record/202504
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/netmizer-search-weixin-nodeid-rce.html
- https://mrxn.net/jswz/netmizer-search-search-appname-rce.html
---

# Netmizer流量管理系统 weibo.php 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Es8_KKUr58pKtB8OgGjztuR1WHhCb3qgXYFXEFf9kMKsavb-sGHXR2GAfBMsuoITBGYXBcI0jeEdjbvspEU0gQaQMt1lGehGsxSUakhNKyQMWdXzlBfT7w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：NetMizer流量管理系统
- **收录日期**：2025-05-07
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/netmizer-search-weibo-nodeid-rce.html
- https://blog.csdn.net/2301_81383433/article/details/146515867
- https://mrxn.net/record/202504
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/netmizer-search-weixin-nodeid-rce.html
- https://mrxn.net/jswz/netmizer-search-search-appname-rce.html
