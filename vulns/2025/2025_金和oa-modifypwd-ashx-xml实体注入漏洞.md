---
title: 金和OA ModifyPwd.ashx XML实体注入漏洞
cve: ''
severity: 中危
type: XXE
vendor: 金和
product: 金和OA
published: '2025-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ALNJIaHIHHX0Gg12iUJi5pHsl8Ly2hTG89dT86B3bVQZzw9GvhDf_k2H_R67giqreipBD8nVxiyYWwddJy46JOm3HNv4Rj89uw
references:
- https://www.yingjikeji.cn/sys-nd/667.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ActionDataSet%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC
- https://cn-sec.com/archives/3243265.html
- https://cn-sec.com/archives/3028810.html
- http://www.yxfzedu.com/article/3343
- https://github.com/hackoadmin/POC2/blob/main/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_C6_UploadFileDownLoadnew%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_33608000/article/details/136715288
---

# 金和OA ModifyPwd.ashx XML实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ALNJIaHIHHX0Gg12iUJi5pHsl8Ly2hTG89dT86B3bVQZzw9GvhDf_k2H_R67giqreipBD8nVxiyYWwddJy46JOm3HNv4Rj89uw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：金和OA
- **收录日期**：2025-02-12
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.yingjikeji.cn/sys-nd/667.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ActionDataSet%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC
- https://cn-sec.com/archives/3243265.html
- https://cn-sec.com/archives/3028810.html
- http://www.yxfzedu.com/article/3343
- https://github.com/hackoadmin/POC2/blob/main/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_C6_UploadFileDownLoadnew%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_33608000/article/details/136715288
