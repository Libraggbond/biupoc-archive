---
title: TWiki 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: TWiki
published: '2014-10-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9aZ9xvmzNqaRtwH6lob928rl4REM5w0Zxa0hM1taeukoAx1A22zf_hvAXRrKthE0IHrAT78AMW0R
references:
- https://www.cnvd.org.cn/patchInfo/show/50708
- https://www.netanelrub.in/2016/04/29/twiki-arbitrary-file-upload-windows/
- https://seclists.org/fulldisclosure/2014/Oct/45
- https://twiki.org/cgi-bin/view/Codev/SecurityAlertSecureFileUploads
- https://www.tenable.com/plugins/nessus/63638
- https://qkl.seebug.org/vuldb/ssvid-924
- https://nvd.nist.gov/vuln/detail/CVE-2014-7237
---

# TWiki 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9aZ9xvmzNqaRtwH6lob928rl4REM5w0Zxa0hM1taeukoAx1A22zf_hvAXRrKthE0IHrAT78AMW0R) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：TWiki
- **收录日期**：2014-10-16
- **PoC 状态**：Not yet public

## 描述

TWiki是美国软件开发者Peter Thoeny所研发的一套基于Perl语言的开源Wiki程序，是一个基于Web的网站协作平台，它可用于项目开发管理、文档管理、知识库管理以及其他协作工作。 TWiki 6.0.0及之前版本的lib/TWiki/Sandbox.pm文件中存在安全漏洞，该漏洞源于bin/upload.cgi脚本没有充分过滤文件名。当程序运行在Windows操作系统上时，远程攻击者可借助空字节（‘%00’）利用该漏洞绕过既定的访问限制，上传任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/patchInfo/show/50708
- https://www.netanelrub.in/2016/04/29/twiki-arbitrary-file-upload-windows/
- https://seclists.org/fulldisclosure/2014/Oct/45
- https://twiki.org/cgi-bin/view/Codev/SecurityAlertSecureFileUploads
- https://www.tenable.com/plugins/nessus/63638
- https://qkl.seebug.org/vuldb/ssvid-924
- https://nvd.nist.gov/vuln/detail/CVE-2014-7237
