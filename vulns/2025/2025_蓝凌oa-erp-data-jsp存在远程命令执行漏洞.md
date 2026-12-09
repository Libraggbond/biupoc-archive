---
title: 蓝凌OA erp_data.jsp存在远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: landray
product: 蓝凌EKP
published: '2025-09-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z7qEllka9eO7l1PvhaFmb5CENImHdv_PGYk5lB0fjCebrn_hp0HY7efsoOmTy_Jjb-nf5545xxF2DVQbzC9aZEunFWX8E5a1AznJvcRZ
references:
- https://blog.csdn.net/LongL_GuYu/article/details/140599529
- https://cn-sec.com/archives/1249492.html
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/LandrayEkpAudit.md
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://stack.chaitin.com/poc/detail/148
---

# 蓝凌OA erp_data.jsp存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z7qEllka9eO7l1PvhaFmb5CENImHdv_PGYk5lB0fjCebrn_hp0HY7efsoOmTy_Jjb-nf5545xxF2DVQbzC9aZEunFWX8E5a1AznJvcRZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：蓝凌EKP
- **收录日期**：2025-09-11
- **PoC 状态**：Not yet public

## 描述

蓝凌OA erp_data.jsp存在远程命令执行漏洞，攻击者可利用漏洞构造恶意请求，执行任意命令进而控制整个服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/LongL_GuYu/article/details/140599529
- https://cn-sec.com/archives/1249492.html
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/LandrayEkpAudit.md
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://stack.chaitin.com/poc/detail/148
