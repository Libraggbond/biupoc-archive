---
title: Oracle WebLogic Server 组件反序列化远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: oracle
product: Oracle
published: '2019-10-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FRIQe-5dAnKOdcIsLjGsZ9HnJpybFHEASJs1bx4LaEBsZ7Kn72yzFJjtDOrhyS0GRmFyQj-bwOO8hGjy8b1cbx-wkTCV0ELLJ_SLIjnbhwo-31OoxkM7xeIIXFE
references:
- https://www.oracle.com/security-alerts/alert-cve-2019-2725.html
- https://www.oracle.com/security-alerts/alert-cve-2019-2729.html
- https://www.cnblogs.com/pursue-security/p/17029495.html
- https://cloud.tencent.com/developer/article/2168615
- https://zone.ci/aliyun/ali_highrisk/12320.html
- https://www.h3c.com/cn/d_201807/1095276_30003_0.htm
- https://nic.tiangong.edu.cn/2020/0320/c236a52038/page.htm
- https://github.com/Threekiii/Awesome-POC/blob/master/%E4%B8%AD%E9%97%B4%E4%BB%B6%E6%BC%8F%E6%B4%9E/Weblogic%20WLS%20Core%20Components%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2018-2628.md
- https://www.secrss.com/articles/3988
- https://www.tenable.com/plugins/nessus/126262
---

# Oracle WebLogic Server 组件反序列化远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FRIQe-5dAnKOdcIsLjGsZ9HnJpybFHEASJs1bx4LaEBsZ7Kn72yzFJjtDOrhyS0GRmFyQj-bwOO8hGjy8b1cbx-wkTCV0ELLJ_SLIjnbhwo-31OoxkM7xeIIXFE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Oracle
- **收录日期**：2019-10-17
- **PoC 状态**：Not yet public

## 描述

CVE-2019-2891中，未经授权的攻击者可以通过精心构造的HTTP请求向Console组件发起请求，从而接管WebLogic服务器。CVE-2019-2890中，未经授权的攻击者则通过构造T3协议请求，绕过WebLoig的反序列化黑名单，从而接管WebLogic服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.oracle.com/security-alerts/alert-cve-2019-2725.html
- https://www.oracle.com/security-alerts/alert-cve-2019-2729.html
- https://www.cnblogs.com/pursue-security/p/17029495.html
- https://cloud.tencent.com/developer/article/2168615
- https://zone.ci/aliyun/ali_highrisk/12320.html
- https://www.h3c.com/cn/d_201807/1095276_30003_0.htm
- https://nic.tiangong.edu.cn/2020/0320/c236a52038/page.htm
- https://github.com/Threekiii/Awesome-POC/blob/master/%E4%B8%AD%E9%97%B4%E4%BB%B6%E6%BC%8F%E6%B4%9E/Weblogic%20WLS%20Core%20Components%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2018-2628.md
- https://www.secrss.com/articles/3988
- https://www.tenable.com/plugins/nessus/126262
