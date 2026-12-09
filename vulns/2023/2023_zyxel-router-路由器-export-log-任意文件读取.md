---
title: ZyXEL Router 路由器 Export_Log 任意文件读取
cve: ''
severity: 高危
type: 文件读取
vendor: zyxel
product: Zyxel
published: '2023-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CLxAsppNTGLi8xndX2o4A8aSmdkLjC0cwbbdoHfVKDGnvm43JMabPYxyQ1HkCQ3wiCCbICx0dW7GfkfDYWSIpilbuMQgBHFbndxjZNs5Sg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2023-28770
- https://sec-consult.com/vulnerability-lab/advisory/multiple-critical-vulnerabilities-in-multiple-zyxel-devices/
- https://www.sentinelone.com/vulnerability-database/cve-2023-28770/
- https://attackerkb.com/topics/tPAvkwQgDK/cve-2023-28770
- https://cn-sec.com/archives/797676.html
- https://blog.csdn.net/ptsecurity/article/details/131443904
- https://github.com/Nriver/wy876-POC
- https://www.rapid7.com/db/modules/exploit/linux/http/zyxel_lfi_unauth_ssh_rce/
---

# ZyXEL Router 路由器 Export_Log 任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CLxAsppNTGLi8xndX2o4A8aSmdkLjC0cwbbdoHfVKDGnvm43JMabPYxyQ1HkCQ3wiCCbICx0dW7GfkfDYWSIpilbuMQgBHFbndxjZNs5Sg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Zyxel
- **收录日期**：2023-06-12
- **PoC 状态**：Not yet public

## 描述

ZyXEL routers 是ZyXEL公司的多款路由器产品。多款ZyXEL路由器 /Export_Log 存在任意文件读取漏洞，攻击者可获取用户密码等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2023-28770
- https://sec-consult.com/vulnerability-lab/advisory/multiple-critical-vulnerabilities-in-multiple-zyxel-devices/
- https://www.sentinelone.com/vulnerability-database/cve-2023-28770/
- https://attackerkb.com/topics/tPAvkwQgDK/cve-2023-28770
- https://cn-sec.com/archives/797676.html
- https://blog.csdn.net/ptsecurity/article/details/131443904
- https://github.com/Nriver/wy876-POC
- https://www.rapid7.com/db/modules/exploit/linux/http/zyxel_lfi_unauth_ssh_rce/
