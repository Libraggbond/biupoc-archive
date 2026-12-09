---
title: Microsoft SQL Server 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: microsoft
product: Microsoft SQL Server
published: '2015-07-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7_psJQWo-VQ97P-m5Su7-BNoLPbg2PYN9Q1maUGpELmbvVnoVOPC8lnB15MFyrKggcvDnbaxn4dp6fc1sXXAPMZrRrgGrFTe
references:
- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-sql-server-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2818a7b2-6bfc-d68d-364f-2c067bb7de87
- https://zhuanlan.zhihu.com/p/188322730
- https://blog.csdn.net/weixin_45006525/article/details/116147471
- https://sites.lynu.edu.cn/xxhzx/info/1165/1457.htm
- https://avd.aliyun.com/detail?id=AVD-2024-37338
- https://support.microsoft.com/zh-cn/topic/ms15-058-sql-server-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2015-%E5%B9%B4-7-%E6%9C%88-14-%E6%97%A5-9efc50a5-e1ec-13cd-0393-38e67ff521a2
- https://www.cnvd.org.cn/patchInfo/show/654411
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2020-0618
- https://nvd.nist.gov/vuln/detail/CVE-2020-0618
- https://support.microsoft.com/en-us/topic/kb4535305-sql-server-reporting-services-remote-code-execution-vulnerability-e99ba219-150b-e13f-0629-38804272a32d
---

# Microsoft SQL Server 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7_psJQWo-VQ97P-m5Su7-BNoLPbg2PYN9Q1maUGpELmbvVnoVOPC8lnB15MFyrKggcvDnbaxn4dp6fc1sXXAPMZrRrgGrFTe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Microsoft SQL Server
- **收录日期**：2015-07-15
- **PoC 状态**：Not yet public

## 描述

Microsoft SQL Server是美国微软（Microsoft）公司开发和维护的一套应用在Microsoft Windows系统下的大型商业数据库系统。 Microsoft SQL Server不正确地处理对未初始化内容的内部函数调用时，存在远程代码执行漏洞。攻击者可通过运行经特殊设计的查询（旨在从错误地址执行虚拟函数，导致对未初始化的内存进行函数调用），利用此漏洞完全控制受影响的系统。以下版本受到影响：Microsoft SQL Server 2008 SP3 和SP4, 2008 R2 SP2和SP3，2012 SP1和SP2，2014。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-sql-server-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2818a7b2-6bfc-d68d-364f-2c067bb7de87
- https://zhuanlan.zhihu.com/p/188322730
- https://blog.csdn.net/weixin_45006525/article/details/116147471
- https://sites.lynu.edu.cn/xxhzx/info/1165/1457.htm
- https://avd.aliyun.com/detail?id=AVD-2024-37338
- https://support.microsoft.com/zh-cn/topic/ms15-058-sql-server-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2015-%E5%B9%B4-7-%E6%9C%88-14-%E6%97%A5-9efc50a5-e1ec-13cd-0393-38e67ff521a2
- https://www.cnvd.org.cn/patchInfo/show/654411
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2020-0618
- https://nvd.nist.gov/vuln/detail/CVE-2020-0618
- https://support.microsoft.com/en-us/topic/kb4535305-sql-server-reporting-services-remote-code-execution-vulnerability-e99ba219-150b-e13f-0629-38804272a32d
