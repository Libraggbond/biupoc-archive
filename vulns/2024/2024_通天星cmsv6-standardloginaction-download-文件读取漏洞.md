---
title: 通天星CMSV6 StandardLoginAction_downLoad 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 通天星CMS V6
published: '2024-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gxs2s07drCOUXSIiOVzpH9eDeAHiSIEUxYUCEGM_G1F3B6KrtlKljMJj2LeVJ7Vfk_mlJ1Qa_uTcgKV-G6oYJVGT6g7CZghNDm0Z0ZhepmqXLKbbu3xQikg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0downloadLogger%E6%8E%A5%E5%8F%A3%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://y4tacker.github.io/2024/05/18/year/2024/5/%E6%B5%85%E6%9E%90%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E5%AE%9A%E4%BD%8D%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://it.idocdown.com/app/articles/blogs/detail/11495
- https://blog.csdn.net/baidu_25299117/article/details/140690863
- https://www.siukwai.com/archives/NhNd3AQ4
- https://cn-sec.com/archives/2898779.html
- https://www.ddpoc.com/DVB-2024-6232.html
- https://blog.csdn.net/weixin_59047731/article/details/140715709
- https://cn-sec.com/archives/2559551.html
- https://rivers.chaitin.cn/blog/cq94arh0lnechd242sq0
- https://stack.chaitin.com/vuldb/detail/9d1ddd75-8817-4132-9b10-e1f39fc2768a
- https://www.secevery.com/toBugInfo?id=1821474853614690306
---

# 通天星CMSV6 StandardLoginAction_downLoad 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gxs2s07drCOUXSIiOVzpH9eDeAHiSIEUxYUCEGM_G1F3B6KrtlKljMJj2LeVJ7Vfk_mlJ1Qa_uTcgKV-G6oYJVGT6g7CZghNDm0Z0ZhepmqXLKbbu3xQikg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：通天星CMS V6
- **收录日期**：2024-08-06
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0downloadLogger%E6%8E%A5%E5%8F%A3%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://y4tacker.github.io/2024/05/18/year/2024/5/%E6%B5%85%E6%9E%90%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E5%AE%9A%E4%BD%8D%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://it.idocdown.com/app/articles/blogs/detail/11495
- https://blog.csdn.net/baidu_25299117/article/details/140690863
- https://www.siukwai.com/archives/NhNd3AQ4
- https://cn-sec.com/archives/2898779.html
- https://www.ddpoc.com/DVB-2024-6232.html
- https://blog.csdn.net/weixin_59047731/article/details/140715709
- https://cn-sec.com/archives/2559551.html
- https://rivers.chaitin.cn/blog/cq94arh0lnechd242sq0
- https://stack.chaitin.com/vuldb/detail/9d1ddd75-8817-4132-9b10-e1f39fc2768a
- https://www.secevery.com/toBugInfo?id=1821474853614690306
