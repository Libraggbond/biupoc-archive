---
title: Nacos未授权下载配置信息漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: alibaba
product: Nacos
published: '2024-09-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Eglgif3CCmxb76iOueDQ9z_l8LIrhVURbFKjqSxgyY_lH8-b07fAgWLSpsRmSq_WUEHON3YyV6cEk3ytPSkCuqY
references:
- https://www.birdy02.com/2024/09/23/0d731b35-a0fa-4a02-955f-d60f465384fd
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cloud/Nacos-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17659136.html
- https://developer.aliyun.com/article/1518034
- https://cn-sec.com/archives/3439312.html
- https://nacos.io/blog/faq/nacos-user-question-history15641/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Nacos/Nacos%E6%9C%AA%E6%8E%88%E6%9D%83%E4%B8%8B%E8%BD%BD%E9%85%8D%E7%BD%AE%E4%BF%A1%E6%81%AF.md
- https://cloud.tencent.com/developer/article/2070445
- https://blog.csdn.net/xue317378914/article/details/145327114
- https://www.gksec.com/nacos_unauthorized.html
- https://whoopscs.com/posts/nacos-vuln-list/
- https://zhuanlan.zhihu.com/p/687410268
- https://nacos.io/blog/faq/nacos-user-question-history16278/
- https://www.h3c.com/cn/d_202112/1519680_30003_0.htm
- https://nvd.nist.gov/vuln/detail/CVE-2021-29441
- https://www.sentinelone.com/vulnerability-database/cve-2021-29441/
- https://github.com/Sec-Fork/POC-20250106/blob/main/Nacos/Nacos%E6%9C%AA%E6%8E%88%E6%9D%83%E4%B8%8B%E8%BD%BD%E9%85%8D%E7%BD%AE%E4%BF%A1%E6%81%AF.md
- https://github.com/zeroChen00/exp-poc/blob/main/Nacos%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E4%B8%8B%E8%BD%BD%E9%85%8D%E7%BD%AE%E4%BF%A1%E6%81%AF%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC
- https://github.com/Sec-Fork/POC-20250106
- https://github.com/zeroChen00/exp-poc
- https://www.exploit-db.com/exploits/51205
- https://nvd.nist.gov/vuln/detail/CVE-2021-43116
- https://www.tenable.com/plugins/nessus/154416
- https://github.com/vulhub/vulhub/blob/master/nacos/CVE-2021-29442/poc.py
---

# Nacos未授权下载配置信息漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Eglgif3CCmxb76iOueDQ9z_l8LIrhVURbFKjqSxgyY_lH8-b07fAgWLSpsRmSq_WUEHON3YyV6cEk3ytPSkCuqY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Nacos
- **收录日期**：2024-09-24
- **PoC 状态**：Not yet public

## 描述

未授权访问漏洞是指攻击者未经过身份验证或绕过身份验证机制，就能够访问系统资源或执行敏感操作的安全漏洞。这种漏洞可能导致敏感信息泄露、数据篡改、服务中断等严重后果，给系统安全性带来极大威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.birdy02.com/2024/09/23/0d731b35-a0fa-4a02-955f-d60f465384fd
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cloud/Nacos-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17659136.html
- https://developer.aliyun.com/article/1518034
- https://cn-sec.com/archives/3439312.html
- https://nacos.io/blog/faq/nacos-user-question-history15641/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Nacos/Nacos%E6%9C%AA%E6%8E%88%E6%9D%83%E4%B8%8B%E8%BD%BD%E9%85%8D%E7%BD%AE%E4%BF%A1%E6%81%AF.md
- https://cloud.tencent.com/developer/article/2070445
- https://blog.csdn.net/xue317378914/article/details/145327114
- https://www.gksec.com/nacos_unauthorized.html
- https://whoopscs.com/posts/nacos-vuln-list/
- https://zhuanlan.zhihu.com/p/687410268
- https://nacos.io/blog/faq/nacos-user-question-history16278/
- https://www.h3c.com/cn/d_202112/1519680_30003_0.htm
- https://nvd.nist.gov/vuln/detail/CVE-2021-29441
- https://www.sentinelone.com/vulnerability-database/cve-2021-29441/
- https://github.com/Sec-Fork/POC-20250106/blob/main/Nacos/Nacos%E6%9C%AA%E6%8E%88%E6%9D%83%E4%B8%8B%E8%BD%BD%E9%85%8D%E7%BD%AE%E4%BF%A1%E6%81%AF.md
- https://github.com/zeroChen00/exp-poc/blob/main/Nacos%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E4%B8%8B%E8%BD%BD%E9%85%8D%E7%BD%AE%E4%BF%A1%E6%81%AF%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC
- https://github.com/Sec-Fork/POC-20250106
- https://github.com/zeroChen00/exp-poc
- https://www.exploit-db.com/exploits/51205
- https://nvd.nist.gov/vuln/detail/CVE-2021-43116
- https://www.tenable.com/plugins/nessus/154416
- https://github.com/vulhub/vulhub/blob/master/nacos/CVE-2021-29442/poc.py
