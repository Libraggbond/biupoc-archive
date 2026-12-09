---
title: D-Link NAS /cgi-bin/scan_dsk.cgi 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: d-link
product: D-Link NAS
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Wv50PKLfaywBGFa6ktKn_3IP1Uo3fiMZPGiR-VBqsovIQNrtaUpLrftOYrIruxb3XpjcMD0j5wzcNCAkwIOkuSU2itn2YKl7cz-E
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/D-Link/D-Link-NAS%E6%8E%A5%E5%8F%A3sc_mgr.cgi%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_69775412/article/details/138335979
- https://nic.seu.edu.cn/info/1047/1255.htm
- https://www.anquanke.com/post/id/295352
- https://www.darkreading.com/cloud-security/92k-dlink-nas-critical-command-injection-bug
- https://nvd.nist.gov/vuln/detail/CVE-2024-3273
- https://supportannouncement.us.dlink.com/security/publication.aspx?name=SAP10383
- https://www.crowdsec.net/blog/exploit-attacks-dlink-nas-cve-2024-3273
- https://blog.csdn.net/xc_214/article/details/143886794
- https://www.cyfirma.com/research/cve-2024-10914-a-critical-vulnerability-in-d-link-nas-devices/
---

# D-Link NAS /cgi-bin/scan_dsk.cgi 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wv50PKLfaywBGFa6ktKn_3IP1Uo3fiMZPGiR-VBqsovIQNrtaUpLrftOYrIruxb3XpjcMD0j5wzcNCAkwIOkuSU2itn2YKl7cz-E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：D-Link NAS
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

‌D-Link 是一种基于网络的存储解决方案，提供大容量存储空间，并通过网络连接访问和管理数据。它适用于企业，可以作为企业云盘使用，为企业员工提供方便快捷的存储和共享服务‌。该漏洞是"scan_dsk.cgi"脚本中的命令注入漏洞，允许远程攻击者通过特制的 HTTP GET 请求执行任意命令。同时该漏洞特别影响"scan_dsk.cgi 脚本的"ScanDisk_run_e2fsck"命令中的"f_dev"参数。由于输入过滤不充分，注入"f_dev"参数的恶意命令可能导致未经授权的命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/D-Link/D-Link-NAS%E6%8E%A5%E5%8F%A3sc_mgr.cgi%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_69775412/article/details/138335979
- https://nic.seu.edu.cn/info/1047/1255.htm
- https://www.anquanke.com/post/id/295352
- https://www.darkreading.com/cloud-security/92k-dlink-nas-critical-command-injection-bug
- https://nvd.nist.gov/vuln/detail/CVE-2024-3273
- https://supportannouncement.us.dlink.com/security/publication.aspx?name=SAP10383
- https://www.crowdsec.net/blog/exploit-attacks-dlink-nas-cve-2024-3273
- https://blog.csdn.net/xc_214/article/details/143886794
- https://www.cyfirma.com/research/cve-2024-10914-a-critical-vulnerability-in-d-link-nas-devices/
