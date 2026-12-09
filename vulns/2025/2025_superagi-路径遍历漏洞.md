---
title: SuperAGI 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: SuperAGI
published: '2025-06-23 00:13:29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uSHItKYW19gjega9uGmFeK20BULrnweDg-IfnKiB2dZKqum70dW1VR0OLLdkfk108JFURQ
references:
- https://www.sentinelone.com/vulnerability-database/cve-2026-6615/
- https://www.codeant.ai/vulnerability-database/cve-2026-6615
- https://www.redpacketsecurity.com/cve-alert-cve-2026-6615-transformeroptimus-superagi/
- https://nvd.nist.gov/vuln/detail/CVE-2025-51475
- https://github.com/TransformerOptimus/SuperAGI/issues/1466
- https://vuldb.com/submit/593614
- https://www.gecko.security/blog/cve-2025-51475
- https://nvd.nist.gov/vuln/detail/CVE-2025-6280
- https://github.com/TransformerOptimus/SuperAGI/pull/1463
- https://cve.imfht.com/intel/583113?lang=en
---

# SuperAGI 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uSHItKYW19gjega9uGmFeK20BULrnweDg-IfnKiB2dZKqum70dW1VR0OLLdkfk108JFURQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：SuperAGI
- **收录日期**：2025-06-23 00:13:29
- **PoC 状态**：Not yet public

## 描述

SuperAGI是SuperAGI开源的一个开源基础设施应用程序。用于构建组件、工具、框架和模型以实现开源 AGI。 SuperAGI 0.0.14及之前版本存在路径遍历漏洞，该漏洞源于组件EmailToolKit中文件SuperAGI/superagi/helper/read_email.py函数download_attachment存在路径遍历。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2026-6615/
- https://www.codeant.ai/vulnerability-database/cve-2026-6615
- https://www.redpacketsecurity.com/cve-alert-cve-2026-6615-transformeroptimus-superagi/
- https://nvd.nist.gov/vuln/detail/CVE-2025-51475
- https://github.com/TransformerOptimus/SuperAGI/issues/1466
- https://vuldb.com/submit/593614
- https://www.gecko.security/blog/cve-2025-51475
- https://nvd.nist.gov/vuln/detail/CVE-2025-6280
- https://github.com/TransformerOptimus/SuperAGI/pull/1463
- https://cve.imfht.com/intel/583113?lang=en
