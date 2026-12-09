---
title: 万户OA DownloadServlet 接口存在任意文件读取漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: 万户
product: 万户OA
published: '2022-09-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FBsksfKklvmq6wsj0_WhFY7tHQ1Aeg5hTDljgVRobU3ctJbMaGIgkYFiw4THdE6MwyZPld-fYM3nWshd3uHneq7bUg8IJFQq--vmDeq7lVHAKh-_Ao_AUg
references:
- https://www.cnblogs.com/pursue-security/p/17677471.html
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DownloadServlet%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/1484074.html
- https://security.zone.ci/aliyun/ali_highrisk/303675.html
- https://www.duoweizhe.com/dwz_ldfx/40.html
- https://buaq.net/go-155255.html
---

# 万户OA DownloadServlet 接口存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FBsksfKklvmq6wsj0_WhFY7tHQ1Aeg5hTDljgVRobU3ctJbMaGIgkYFiw4THdE6MwyZPld-fYM3nWshd3uHneq7bUg8IJFQq--vmDeq7lVHAKh-_Ao_AUg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：万户OA
- **收录日期**：2022-09-02
- **PoC 状态**：Not yet public

## 描述

万户ezOFFICE协同管理平台是一个综合信息基础应用平台。万户ezOFFICE协同管理平台存在任意文件下载漏洞。攻击者可利用漏洞下载任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17677471.html
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DownloadServlet%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/1484074.html
- https://security.zone.ci/aliyun/ali_highrisk/303675.html
- https://www.duoweizhe.com/dwz_ldfx/40.html
- https://buaq.net/go-155255.html
