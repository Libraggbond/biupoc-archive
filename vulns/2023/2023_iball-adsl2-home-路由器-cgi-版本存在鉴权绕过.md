---
title: iBall ADSL2 + Home 路由器 CGI 版本存在鉴权绕过
cve: ''
severity: 高危
type: 逻辑漏洞
vendor: ''
product: iBall ADSL2+Home路由器
published: '2023-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uLVOt8-YK5hFCXbpN8Pvhen52hsJWauKLZZstRdRw-miWYUV9D9HLcA9QJ0Q5OIj4EDQpPWDuiOVBzbOH-YU9v981myzDKTE6vbRlG9R2XsyeWF_
references:
- https://www.exploit-db.com/exploits/42740
- https://www.cvedetails.com/cve/CVE-2017-14244/
- https://nvd.nist.gov/vuln/detail/cve-2017-14244
- https://seclists.org/fulldisclosure/2017/Mar/27
- https://007software.net/iball-150m-wireless-n-adsl2-router-authentication-bypass/
- https://cxsecurity.com/issue/WLB-2015060152
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:IBALL-ADSL-AUTH-BYPASS.html
---

# iBall ADSL2 + Home 路由器 CGI 版本存在鉴权绕过

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uLVOt8-YK5hFCXbpN8Pvhen52hsJWauKLZZstRdRw-miWYUV9D9HLcA9QJ0Q5OIj4EDQpPWDuiOVBzbOH-YU9v981myzDKTE6vbRlG9R2XsyeWF_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：逻辑漏洞
- **影响产品**：iBall ADSL2+Home路由器
- **收录日期**：2023-03-13
- **PoC 状态**：Not yet public

## 描述

iBall ADSL2 + Home路由器在通过cgi版本访问页面时没有正确认证。 这可能允许远程攻击者访问敏感信息并执行诸如重置路由器，下载备份配置，上传备份等操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/42740
- https://www.cvedetails.com/cve/CVE-2017-14244/
- https://nvd.nist.gov/vuln/detail/cve-2017-14244
- https://seclists.org/fulldisclosure/2017/Mar/27
- https://007software.net/iball-150m-wireless-n-adsl2-router-authentication-bypass/
- https://cxsecurity.com/issue/WLB-2015060152
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:IBALL-ADSL-AUTH-BYPASS.html
