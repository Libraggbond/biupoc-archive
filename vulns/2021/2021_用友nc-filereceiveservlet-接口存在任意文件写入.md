---
title: 用友NC /FileReceiveServlet 接口存在任意文件写入
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友NC
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cIZXARY1oPF6zjvP2qM2aNjlySOHlsyaJApMpYYJnDNp-OicJ9wkK5gwS9T6jJDAVnOhLSF4l4w8JcpBxDVyeXc4nwogU0iVLy8yaEkFjeZOli12PuA
references:
- https://www.cnblogs.com/pursue-security/p/17794584.html
- https://cangqingzhe.github.io/2021/10/23/%E7%94%A8%E5%8F%8BNC6-5%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://cn-sec.com/archives/2954547.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-FileReceiveServlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2022-1158605
- https://zone.ci/aliyun/ali_nonvd/243486.html
- https://blog.csdn.net/weixin_29786123/article/details/116253540
- https://cn-sec.com/archives/2190450.html
---

# 用友NC /FileReceiveServlet 接口存在任意文件写入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cIZXARY1oPF6zjvP2qM2aNjlySOHlsyaJApMpYYJnDNp-OicJ9wkK5gwS9T6jJDAVnOhLSF4l4w8JcpBxDVyeXc4nwogU0iVLy8yaEkFjeZOli12PuA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友NC
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

NC Cloud是一款大型企业数字化平台， 聚焦数字化管理、数字化经营、数字化商业，帮助大型企业实现 人、财、物、客的全面数字化。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17794584.html
- https://cangqingzhe.github.io/2021/10/23/%E7%94%A8%E5%8F%8BNC6-5%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://cn-sec.com/archives/2954547.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-FileReceiveServlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2022-1158605
- https://zone.ci/aliyun/ali_nonvd/243486.html
- https://blog.csdn.net/weixin_29786123/article/details/116253540
- https://cn-sec.com/archives/2190450.html
