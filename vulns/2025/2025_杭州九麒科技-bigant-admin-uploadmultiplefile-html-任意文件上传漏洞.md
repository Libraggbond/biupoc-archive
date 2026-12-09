---
title: 杭州九麒科技 BigAnt-Admin uploadMultipleFile.html 任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: ''
product: BigAnt
published: '2025-03-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/P8q0FU_5kYTgWAFawwDS7dnliRtrkAA148r1_2kfHW3c-4MRsdqzyoUkYz5bHFUet7Gaqjqqd9S6CiIqGI9FOgN3QS0j_G1HoL7jRKmMjtegmPU7X16V39EAPNQKEbbGs2dHvlAFkGQFU0U
references:
- https://www.ddpoc.com/DVB-2025-9001.html
- https://cn-sec.com/archives/3922830.html
- https://cn-sec.com/archives/4095059.html
- https://github.com/tanjiti/sec_profile/blob/main/README_202505.md
- https://nosec.org/m/share/5902.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
---

# 杭州九麒科技 BigAnt-Admin uploadMultipleFile.html 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P8q0FU_5kYTgWAFawwDS7dnliRtrkAA148r1_2kfHW3c-4MRsdqzyoUkYz5bHFUet7Gaqjqqd9S6CiIqGI9FOgN3QS0j_G1HoL7jRKmMjtegmPU7X16V39EAPNQKEbbGs2dHvlAFkGQFU0U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：BigAnt
- **收录日期**：2025-03-23
- **PoC 状态**：Not yet public

## 描述

杭州九麒科技开发的 BigAnt 协同办公软件中，`BigAnt-Admin` 模块的 `uploadMultipleFile.html`文件上传功能存在远程代码执行（RCE）漏洞。该漏洞可能允许攻击者通过上传恶意文件（如 JSP、PHP等），绕过文件类型和大小限制，在服务器上执行任意代码，从而完全控制目标系统。此类漏洞严重威胁系统安全，可能导致数据泄露、服务中断或进一步渗透内网。建议立即修复漏洞，加强文件上传的格式验证和权限控制，并限制上传文件的执行权限，以确保系统的安全性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9001.html
- https://cn-sec.com/archives/3922830.html
- https://cn-sec.com/archives/4095059.html
- https://github.com/tanjiti/sec_profile/blob/main/README_202505.md
- https://nosec.org/m/share/5902.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
