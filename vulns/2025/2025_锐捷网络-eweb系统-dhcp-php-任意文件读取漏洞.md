---
title: 锐捷网络-EWEB系统 dhcp.php 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 锐捷
product: 锐捷网络EWB系统
published: '2025-05-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/O6SF8_kpuMoa9_fsm8cisVVu7jV8npHhGSH3KX5QBbWZR3d-97XKiT1mbcSBE1IrE_HogznO6OUJxy9tfLgee-nMtYcKxFnh0ecrcVrO-0532bA2
references:
- https://mrxn.net/jswz/ruijieweb-dhcp-fileread.html
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://cn-sec.com/archives/4381006.html
- https://mrxn.net/jswz/ruijieweb-ipam-fileread.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-08421
- https://mrxn.net/jswz/ruijieweb-check-fileread.html
- https://www.secevery.com/toBugInfo?id=1915321044627668994
---

# 锐捷网络-EWEB系统 dhcp.php 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O6SF8_kpuMoa9_fsm8cisVVu7jV8npHhGSH3KX5QBbWZR3d-97XKiT1mbcSBE1IrE_HogznO6OUJxy9tfLgee-nMtYcKxFnh0ecrcVrO-0532bA2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：锐捷网络EWB系统
- **收录日期**：2025-05-06
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/ruijieweb-dhcp-fileread.html
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://cn-sec.com/archives/4381006.html
- https://mrxn.net/jswz/ruijieweb-ipam-fileread.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-08421
- https://mrxn.net/jswz/ruijieweb-check-fileread.html
- https://www.secevery.com/toBugInfo?id=1915321044627668994
