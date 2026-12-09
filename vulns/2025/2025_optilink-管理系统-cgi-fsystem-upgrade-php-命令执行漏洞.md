---
title: Optilink 管理系统 /cgi/fsystem/upgrade.php 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行
vendor: ''
product: Optilink
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tfb3NY0TLiXD5lIL894RFsPljxBc-qFRVk7R-YHxcYIiNhu0MHu-r3gB4VV795Ju2RbqeFbMEUW4xjdJHnUaDzhzoGgswYBxWZfo8lf2RqXGAFXtOOpWHPiD1gk
references:
- https://www.ddpoc.com/DVB-2025-9070.html
- https://cn-sec.com/archives/4219370.html
- https://www.tutusec.com/1737.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/tag/%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/page/7
---

# Optilink 管理系统 /cgi/fsystem/upgrade.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tfb3NY0TLiXD5lIL894RFsPljxBc-qFRVk7R-YHxcYIiNhu0MHu-r3gB4VV795Ju2RbqeFbMEUW4xjdJHnUaDzhzoGgswYBxWZfo8lf2RqXGAFXtOOpWHPiD1gk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行
- **影响产品**：Optilink
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

Optilink&nbsp;某后台管理系统产品&nbsp;upgrade.php&nbsp;文件存在命令执行漏洞。攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9070.html
- https://cn-sec.com/archives/4219370.html
- https://www.tutusec.com/1737.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/tag/%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/page/7
