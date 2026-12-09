---
title: vBulletin ‘forum/login.php’脚本输入验证漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: vbulletin
product: vBulletin
published: '2013-01-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5rlMzijkz0SgklswjJk3dGlJKsxCpxdVGJ3yHtz_QOtb6URTrEYbhYSYgWF9EB5DE7wWrp_mJ2EfOpRv4Y8qkeE0x0qdvI5kLf_H7jr9YbCUVA
references: []
---

# vBulletin ‘forum/login.php’脚本输入验证漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5rlMzijkz0SgklswjJk3dGlJKsxCpxdVGJ3yHtz_QOtb6URTrEYbhYSYgWF9EB5DE7wWrp_mJ2EfOpRv4Y8qkeE0x0qdvI5kLf_H7jr9YbCUVA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：vBulletin
- **收录日期**：2013-01-01
- **PoC 状态**：Not yet public

## 描述

vBulletin是美国Internet Brands和vBulletin Solutions公司共同开发的一款开源的商业Web论坛程序。 vBulletin 4.1.3和较早版本中的forum/login.php脚本中存在开放重定向漏洞。通过lostpw操作中url参数，远程攻击者利用该漏洞重定向用户到任意网站进而进行钓鱼攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
