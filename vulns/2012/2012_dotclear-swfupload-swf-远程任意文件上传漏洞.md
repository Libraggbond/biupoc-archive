---
title: Dotclear ‘swfupload.swf’远程任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Dotclear
published: '2012-03-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DDTr9eTP2n2VbiiifArpooy0wii8gvvZ3qYG8zLBga0v9QATlkl0kw6UIaUOHx634Nvd7UtEr-KywRFHvgKRa1A_SFtjfh3w_1jake3g8DQ0qWJbwg
references:
- https://www.zixuephp.com/wzht/webanquan/20150417_33884.html
- https://access.redhat.com/security/cve/cve-2011-5083
- https://nvd.nist.gov/vuln/detail/CVE-2011-5083
- https://vigilance.fr/vulnerability/Dotclear-file-upload-via-swfupload-swf-11396
- https://www.invicti.com/web-application-vulnerabilities/dotclear-permissions-privileges-and-access-controls-vulnerability-cve-2011-5083
- https://seclists.org/fulldisclosure/2013/Mar/116
- https://blog.csdn.net/cnbird2008/article/details/8666537
---

# Dotclear ‘swfupload.swf’远程任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DDTr9eTP2n2VbiiifArpooy0wii8gvvZ3qYG8zLBga0v9QATlkl0kw6UIaUOHx634Nvd7UtEr-KywRFHvgKRa1A_SFtjfh3w_1jake3g8DQ0qWJbwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Dotclear
- **收录日期**：2012-03-20
- **PoC 状态**：Not yet public

## 描述

DotClear是一个基于PHP和MySQL的Blog系统。 Dotclear中存在远程任意文件上传漏洞，该漏洞源于对用户提供的输入未经充分过滤。攻击者可利用此漏洞在web服务器进程上下文中上传任意代码并运行它，这可能有助于未授权访问或提升权限，也可能执行其他的攻击。Dotclear 2.4.2版本中存在该漏洞，其它版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zixuephp.com/wzht/webanquan/20150417_33884.html
- https://access.redhat.com/security/cve/cve-2011-5083
- https://nvd.nist.gov/vuln/detail/CVE-2011-5083
- https://vigilance.fr/vulnerability/Dotclear-file-upload-via-swfupload-swf-11396
- https://www.invicti.com/web-application-vulnerabilities/dotclear-permissions-privileges-and-access-controls-vulnerability-cve-2011-5083
- https://seclists.org/fulldisclosure/2013/Mar/116
- https://blog.csdn.net/cnbird2008/article/details/8666537
