---
title: Craft CMS generate-transform 反序列化代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: craftcms
product: Craft CMS
published: '2025-04-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/un_m9SSULImR7P10pXrOGxYcVoV3WLIAi2h0s-V0PhhC8YVezuc2Bc4HbGEgsNIJM4oi72b091FWM1vVzUzNjGZ0CusaOsN3_JbPripWpeeCKfsUg_w
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/Craft-CMS-generate-transform-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2025-32432.md
- https://avd.aliyun.com/detail?id=AVD-2025-32432
- https://www.anquanfuwu.net/article/detail/680e01e414037f0e4935dedb
- https://cloud.tencent.com/developer/article/2549763
- https://traditional-chinese.opswat.com/blog/cve-2025-32432-unauthenticated-remote-code-execution-in-craft-cms
- https://blog.csdn.net/m0_46699477/article/details/147567097
- https://juejin.cn/post/7602559134575673380
- https://www.gm7.org/archives/58215
- https://cn-sec.com/archives/4006905.html
- https://craftcms.com/knowledge-base/craft-cms-cve-2025-32432
- https://www.sonicwall.com/blog/craftcms-vulnerability-exposes-systems-to-pre-auth-rce-now-exploited-in-the-wild-cve-2025-32432-
- https://github.com/Sachinart/CVE-2025-32432
- https://www.opswat.com/blog/cve-2025-32432-unauthenticated-remote-code-execution-in-craft-cms
- https://censys.com/advisory/cve-2025-32432/
- https://sensepost.com/blog/2025/investigating-an-in-the-wild-campaign-using-rce-in-craftcms/
- https://www.rapid7.com/db/modules/exploit/linux/http/craftcms_preauth_rce_cve_2025_32432/
- https://www.invicti.com/web-application-vulnerabilities/craft-cms-rce-cve-2025-32432
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2025/CVE-2025-32432.yaml
- https://www.exploit-db.com/exploits/52525
---

# Craft CMS generate-transform 反序列化代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/un_m9SSULImR7P10pXrOGxYcVoV3WLIAi2h0s-V0PhhC8YVezuc2Bc4HbGEgsNIJM4oi72b091FWM1vVzUzNjGZ0CusaOsN3_JbPripWpeeCKfsUg_w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Craft CMS
- **收录日期**：2025-04-28
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/Craft-CMS-generate-transform-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2025-32432.md
- https://avd.aliyun.com/detail?id=AVD-2025-32432
- https://www.anquanfuwu.net/article/detail/680e01e414037f0e4935dedb
- https://cloud.tencent.com/developer/article/2549763
- https://traditional-chinese.opswat.com/blog/cve-2025-32432-unauthenticated-remote-code-execution-in-craft-cms
- https://blog.csdn.net/m0_46699477/article/details/147567097
- https://juejin.cn/post/7602559134575673380
- https://www.gm7.org/archives/58215
- https://cn-sec.com/archives/4006905.html
- https://craftcms.com/knowledge-base/craft-cms-cve-2025-32432
- https://www.sonicwall.com/blog/craftcms-vulnerability-exposes-systems-to-pre-auth-rce-now-exploited-in-the-wild-cve-2025-32432-
- https://github.com/Sachinart/CVE-2025-32432
- https://www.opswat.com/blog/cve-2025-32432-unauthenticated-remote-code-execution-in-craft-cms
- https://censys.com/advisory/cve-2025-32432/
- https://sensepost.com/blog/2025/investigating-an-in-the-wild-campaign-using-rce-in-craftcms/
- https://www.rapid7.com/db/modules/exploit/linux/http/craftcms_preauth_rce_cve_2025_32432/
- https://www.invicti.com/web-application-vulnerabilities/craft-cms-rce-cve-2025-32432
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2025/CVE-2025-32432.yaml
- https://www.exploit-db.com/exploits/52525
