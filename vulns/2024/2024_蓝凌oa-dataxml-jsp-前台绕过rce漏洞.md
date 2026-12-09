---
title: 蓝凌OA dataxml.jsp 前台绕过RCE漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: landray
product: 蓝凌EKP
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0pOMnsuB5N82nok3mEyuXvxbR7S45Hpw09OBOZ5JOCj1riaEGG8ICQVytX7NkiyN77Zpz41uzUqMm0BYzB95rZyvCPCY
references:
- https://stack.chaitin.com/vuldb/detail/a90c5469-9717-478f-a315-791d8e251264
---

# 蓝凌OA dataxml.jsp 前台绕过RCE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0pOMnsuB5N82nok3mEyuXvxbR7S45Hpw09OBOZ5JOCj1riaEGG8ICQVytX7NkiyN77Zpz41uzUqMm0BYzB95rZyvCPCY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：蓝凌EKP
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

蓝凌OA系统的dataxml.jsp文件存在远程代码执行（RCE）漏洞。尽管该系统此前曾出现过后台代码执行漏洞，但此次漏洞更为严重，攻击者可以通过构造特定的POST请求，利用该漏洞将系统中的文件从/ekp/sys/common/目录移动到/resource/help/km/review/目录，随后在前台新的位置执行这些文件，从而达到前台远程代码执行的目的。此漏洞严重威胁系统的安全性和数据完整性，可能导致系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a90c5469-9717-478f-a315-791d8e251264
