---
title: Clash 代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Clash
published: '2025-05-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XQgNyJ_2rC1GVnVsiB4Qp_35H40_P7Lx2FzgWq1i9i47rfsfjoMFK9bAHdm0zA7lYg
references:
- https://github.com/wjl110/Clash_for_Windows-poc-rce-
- https://www.vpsxhq.com/clash-verge-rev-has-a-rce-vulnerability
- https://github.com/yuziiiiiiiiii/Clash-Verge-RCE-POC
- https://linux.do/t/topic/639447
- https://www.hesudu.com/371.htm
- https://v2ex.com/t/1128640
- https://www.ctfiot.com/125056.html
- https://github.com/Fndroid/clash_for_windows_pkg/issues/3891
- https://github.com/Fndroid/clash_for_windows_pkg/issues/2710
- https://qu1u1.cn/archives/clashforwindows%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%88%86%E6%9E%90
- https://cn-sec.com/archives/3899502.html
- https://zone.huoxian.cn/d/2727-clash-for-windows-rce
- https://nvd.nist.gov/vuln/detail/CVE-2023-24205
- https://nvd.nist.gov/vuln/detail/CVE-2022-26255
- https://github.com/ddddhm1234/clash-verge-rce
---

# Clash 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XQgNyJ_2rC1GVnVsiB4Qp_35H40_P7Lx2FzgWq1i9i47rfsfjoMFK9bAHdm0zA7lYg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Clash
- **收录日期**：2025-05-21
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/wjl110/Clash_for_Windows-poc-rce-
- https://www.vpsxhq.com/clash-verge-rev-has-a-rce-vulnerability
- https://github.com/yuziiiiiiiiii/Clash-Verge-RCE-POC
- https://linux.do/t/topic/639447
- https://www.hesudu.com/371.htm
- https://v2ex.com/t/1128640
- https://www.ctfiot.com/125056.html
- https://github.com/Fndroid/clash_for_windows_pkg/issues/3891
- https://github.com/Fndroid/clash_for_windows_pkg/issues/2710
- https://qu1u1.cn/archives/clashforwindows%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%88%86%E6%9E%90
- https://cn-sec.com/archives/3899502.html
- https://zone.huoxian.cn/d/2727-clash-for-windows-rce
- https://nvd.nist.gov/vuln/detail/CVE-2023-24205
- https://nvd.nist.gov/vuln/detail/CVE-2022-26255
- https://github.com/ddddhm1234/clash-verge-rce
