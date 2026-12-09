---
title: Tosei 自助洗衣机 web 管理端 network_test.php 存在远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Tosei
published: '2023-11-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fJqwdCVtFO68Y2Kwsz69hFZa4xFzky_-5mnQ8SAs1tf1F3VRPEtdcrGDdGVEe0rHKIl-LeBdVFam3wHdQD6WX8urhv1d4agTYKLyuk0X8oVYQ_xbiGImkWXAz6k47AAyZJMy2AA7i6YgV0L6404
references:
- https://www.ddpoc.com/DVB-2023-5537.html
---

# Tosei 自助洗衣机 web 管理端 network_test.php 存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fJqwdCVtFO68Y2Kwsz69hFZa4xFzky_-5mnQ8SAs1tf1F3VRPEtdcrGDdGVEe0rHKIl-LeBdVFam3wHdQD6WX8urhv1d4agTYKLyuk0X8oVYQ_xbiGImkWXAz6k47AAyZJMy2AA7i6YgV0L6404) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Tosei
- **收录日期**：2023-11-22
- **PoC 状态**：Not yet public

## 描述

Tosei 自助洗衣机 是日本 Tosei 公司的一个产品。Tosei 自助洗衣机 web 管理端存在安全漏洞，攻击者利用该漏洞可以通过network_test.php 的命令执行,在服务器任意执行代码，获取服务器权限，进而控制整个服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5537.html
