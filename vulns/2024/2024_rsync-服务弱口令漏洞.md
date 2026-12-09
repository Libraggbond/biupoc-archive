---
title: RSYNC 服务弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: Rsync
published: '2024-01-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hFQua-_wv0An-52k5suC0uXBvdZf5ahNqgL2PHKJfbWxQEMGdhf0g9vf0iVLSQQPuENZaLCZ
references: []
---

# RSYNC 服务弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hFQua-_wv0An-52k5suC0uXBvdZf5ahNqgL2PHKJfbWxQEMGdhf0g9vf0iVLSQQPuENZaLCZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Rsync
- **收录日期**：2024-01-25
- **PoC 状态**：Not yet public

## 描述

Rsync 弱口令漏洞访问指的是由于运维人员配置不当或配置了弱密码，使 Rsync 服务映射到外网 IP ，使外网可以访问并且如果没有配置 ACL 或访问密码，导致任何人都可以访问 Rsync 服务来读写目标服务器中的文件。攻击者利用该漏洞可以通过 rsync ip:: 等命令遍历目录，上传甚至下载目录中文件以至于信息泄露，在特定条件下甚至会让攻击者轻而易举上传 webshell 以及重写配置文件，进而控制服务器，危害较大。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
