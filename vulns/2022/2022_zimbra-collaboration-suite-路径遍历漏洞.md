---
title: Zimbra Collaboration Suite 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: zimbra
product: Zimbra
published: '2022-05-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c1Xos2qR6nwKr2X1S1beYME-g2QoQPNzCPel8m_RQqQuWZ2xY0dS7L4jfnoi9VbVUsxq4kUS9BXIUk_6OpahzPZ_jcL2Lg
references:
- https://stack.chaitin.com/vuldb/detail/b02601bf-e9e2-4a9c-9a12-a8457612fa27
- https://nvd.nist.gov/vuln/detail/CVE-2022-27925
- https://www.sentinelone.com/vulnerability-database/cve-2022-27925/
- https://blog.csdn.net/include_voidmain/article/details/125657501
- https://www.rapid7.com/db/modules/exploit/linux/http/zimbra_mboximport_cve_2022_27925/
- https://bishopfox.com/blog/what-the-vuln-zimbra
- https://www.sentinelone.com/vulnerability-database/cve-2022-41352/
- https://github.com/Josexv1/CVE-2022-27925
- https://cve.imfht.com/poc_detail/50a87ee60ae77878f9364f196ecef23d46aae8ef
- https://www.sonarsource.com/blog/zimbra-pre-auth-rce-via-unrar-0day
- https://cloud.tencent.com/developer/article/2612399
- https://zhuanlan.zhihu.com/p/668074856
---

# Zimbra Collaboration Suite 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c1Xos2qR6nwKr2X1S1beYME-g2QoQPNzCPel8m_RQqQuWZ2xY0dS7L4jfnoi9VbVUsxq4kUS9BXIUk_6OpahzPZ_jcL2Lg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Zimbra
- **收录日期**：2022-05-05
- **PoC 状态**：Not yet public

## 描述

Zimbra Collaboration Suite（ZCS）是美国Zimbra的一款开源协同办公套件。该产品包括WebMail、日历、通信录等。 Zimbra Collaboration Suite 8.8.15 和 9.0 存在路径遍历漏洞，具有管理员权限的经过身份验证的用户能够将任意文件上传到系统，从而导致目录遍历。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/b02601bf-e9e2-4a9c-9a12-a8457612fa27
- https://nvd.nist.gov/vuln/detail/CVE-2022-27925
- https://www.sentinelone.com/vulnerability-database/cve-2022-27925/
- https://blog.csdn.net/include_voidmain/article/details/125657501
- https://www.rapid7.com/db/modules/exploit/linux/http/zimbra_mboximport_cve_2022_27925/
- https://bishopfox.com/blog/what-the-vuln-zimbra
- https://www.sentinelone.com/vulnerability-database/cve-2022-41352/
- https://github.com/Josexv1/CVE-2022-27925
- https://cve.imfht.com/poc_detail/50a87ee60ae77878f9364f196ecef23d46aae8ef
- https://www.sonarsource.com/blog/zimbra-pre-auth-rce-via-unrar-0day
- https://cloud.tencent.com/developer/article/2612399
- https://zhuanlan.zhihu.com/p/668074856
