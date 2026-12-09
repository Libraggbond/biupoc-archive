---
title: Novell ZENworks Configuration Management Control Center 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Novell ZENworks Configuration Management Control Center
published: '2013-03-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mHRcwY9rKbbw8mlzJwleKebROjVdG_9DegxYULkxoIAcMTPKNcH7EgGXJB71j-YqKlvWwz19m0xG_A0ESGUTXZhKEQk5hIyL73OKGm0fUWfjJIXETXPcoWMwKXrQiMIt1wHRlcWaAw
references:
- https://www.tenablecloud.cn/plugins/nessus/66914
- https://www.tenablecloud.cn/plugins/nessus/65722
- https://cve.imfht.com/detail/CVE-2013-1080
- https://www.netentsec.com/service/show-153-2452.html
- https://www.linuxidc.com/Linux/2013-03/81691.htm
- https://www.exploit-db.com/exploits/36964
- https://www.rapid7.com/db/modules/exploit/multi/http/zenworks_control_center_upload/
- https://support.microfocus.com/kb/doc.php?id=7011812
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/multi/http/zenworks_control_center_upload.rb
- https://www.tenable.com/plugins/nessus/66914
- https://advisories.checkpoint.com/defense/advisories/public/2013/cpai-2013-1703.html/
---

# Novell ZENworks Configuration Management Control Center 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mHRcwY9rKbbw8mlzJwleKebROjVdG_9DegxYULkxoIAcMTPKNcH7EgGXJB71j-YqKlvWwz19m0xG_A0ESGUTXZhKEQk5hIyL73OKGm0fUWfjJIXETXPcoWMwKXrQiMIt1wHRlcWaAw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Novell ZENworks Configuration Management Control Center
- **收录日期**：2013-03-30
- **PoC 状态**：Not yet public

## 描述

Novell ZENworks Configuration Management（ZCM）是美国Novell公司的一套配置管理解决方案。该方案可借助集成工具，在物理、虚拟和云环境中实现IT管理和业务流程的自动化。 Novell ZENworks Configuration Management (ZCM) 10.3和11.2版本中的web服务器中存在漏洞，该漏洞源于程序对zenworks/jsp/index.jsp没有正确执行身份验证通。通过请求到TCP端口443，远程攻击者利用该漏洞进行目录遍历攻击，从而上传并执行任意程序。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/nessus/66914
- https://www.tenablecloud.cn/plugins/nessus/65722
- https://cve.imfht.com/detail/CVE-2013-1080
- https://www.netentsec.com/service/show-153-2452.html
- https://www.linuxidc.com/Linux/2013-03/81691.htm
- https://www.exploit-db.com/exploits/36964
- https://www.rapid7.com/db/modules/exploit/multi/http/zenworks_control_center_upload/
- https://support.microfocus.com/kb/doc.php?id=7011812
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/multi/http/zenworks_control_center_upload.rb
- https://www.tenable.com/plugins/nessus/66914
- https://advisories.checkpoint.com/defense/advisories/public/2013/cpai-2013-1703.html/
