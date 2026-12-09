---
title: Symantec Endpoint Protection Manager 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Symantec Endpoint Protection Manager
published: '2012-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LbIuWhREOixl2aJHeZuikcxsqwvlz6GYIuszSxHw7WvmXYPIIokxSnK8KhbK3Usxqk28t2zziHO4Kx7N8xIXr-hcF3TmjlOveY3J4Hn-isI-tIBY8uY
references:
- https://www.hkcert.org/tc/security-bulletin/symantec-endpoint-protection-manager-remote-code-execution-vulnerability
- https://www.hkcert.org/security-bulletin/symantec-endpoint-protection-manager-remote-code-execution-vulnerability
- https://www.exploit-db.com/exploits/31853
- https://www.tenablecloud.cn/plugins/nessus/85351
- https://www.nsfocus.net/vulndb/21739
- https://qkl.seebug.org/vuldb/ssvid-88853
- https://www.rapid7.com/db/modules/exploit/windows/antivirus/symantec_endpoint_manager_rce/
- https://www.fortra.com/blog/symantec-endpoint-protection-manager-xxesqli-from-disclosure-to-poc
- https://gbhackers.com/critical-rce-vulnerability/
- https://www.lrqa.com/en/cyber-labs/remote-code-execution-in-broadcom-altiris-irm/
---

# Symantec Endpoint Protection Manager 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LbIuWhREOixl2aJHeZuikcxsqwvlz6GYIuszSxHw7WvmXYPIIokxSnK8KhbK3Usxqk28t2zziHO4Kx7N8xIXr-hcF3TmjlOveY3J4Hn-isI-tIBY8uY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Symantec Endpoint Protection Manager
- **收录日期**：2012-12-19
- **PoC 状态**：Not yet public

## 描述

Symantec Endpoint Protection（SEP）是美国赛门铁克（Symantec）公司的一套防病毒软件。该软件可跨物理和虚拟系统提供安全防护功能。 Symantec Endpoint Protection (SEP) 11.0 RU7-MP3之前版本、12.1 RU2之前版本、Symantec Endpoint Protection Small Business Edition 12.1 RU2之前的12.x版本中的管理控制台中存在漏洞，该漏洞源于没有正确验证PHP脚本的输入。通过未明向量，远程认证攻击者利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hkcert.org/tc/security-bulletin/symantec-endpoint-protection-manager-remote-code-execution-vulnerability
- https://www.hkcert.org/security-bulletin/symantec-endpoint-protection-manager-remote-code-execution-vulnerability
- https://www.exploit-db.com/exploits/31853
- https://www.tenablecloud.cn/plugins/nessus/85351
- https://www.nsfocus.net/vulndb/21739
- https://qkl.seebug.org/vuldb/ssvid-88853
- https://www.rapid7.com/db/modules/exploit/windows/antivirus/symantec_endpoint_manager_rce/
- https://www.fortra.com/blog/symantec-endpoint-protection-manager-xxesqli-from-disclosure-to-poc
- https://gbhackers.com/critical-rce-vulnerability/
- https://www.lrqa.com/en/cyber-labs/remote-code-execution-in-broadcom-altiris-irm/
