---
title: 万户 ezOFFICE /defaultroot/wpsservlet loadFile 文件读取漏洞（CNVD-2021-76461）
cve: ''
severity: 高危
type: 文件读取,两高一弱2025
vendor: 万户
product: 万户ezOFFICE
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GATrXkuOG-ucm7EUSyvf7RItqSStR5vCWiYRkgQXnAhKCnZtClFgF4cLD_ROpdCdauuGT-C-aePbwdiDAbBHSqIfgagG0Xb44YHk8BmcikxbZC02AEbf7WVztdmgU6-b9zhadchBLu0jKOHqNAHbeZW6RQ
references:
- https://github.com/ibaiw/2024Hvv/blob/main/%E4%B8%87%E6%88%B7ezoffice%20wpsservlet%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://ddpoc.com/DVB-2024-7611.html
- https://github.com/laoa1573/wy876/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezoffice%20wpsservlet%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://developer.baidu.com/article/details/2773946
- https://www.cnblogs.com/pursue-security/p/17677471.html
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DownloadServlet%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7-ezOFFICE-download_ftp.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://cloud.baidu.com/article/2773355
- https://zhuanlan.zhihu.com/p/653161860
---

# 万户 ezOFFICE /defaultroot/wpsservlet loadFile 文件读取漏洞（CNVD-2021-76461）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GATrXkuOG-ucm7EUSyvf7RItqSStR5vCWiYRkgQXnAhKCnZtClFgF4cLD_ROpdCdauuGT-C-aePbwdiDAbBHSqIfgagG0Xb44YHk8BmcikxbZC02AEbf7WVztdmgU6-b9zhadchBLu0jKOHqNAHbeZW6RQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,两高一弱2025
- **影响产品**：万户ezOFFICE
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

万户 ezOFFICE 是一款广泛应用于企业办公自动化（OA）系统的软件。该漏洞存在于文件读取功能中，攻击者可以通过构造特定请求读取服务器上的敏感文件，如配置文件、源代码等，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ibaiw/2024Hvv/blob/main/%E4%B8%87%E6%88%B7ezoffice%20wpsservlet%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://ddpoc.com/DVB-2024-7611.html
- https://github.com/laoa1573/wy876/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezoffice%20wpsservlet%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://developer.baidu.com/article/details/2773946
- https://www.cnblogs.com/pursue-security/p/17677471.html
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DownloadServlet%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7-ezOFFICE-download_ftp.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://cloud.baidu.com/article/2773355
- https://zhuanlan.zhihu.com/p/653161860
