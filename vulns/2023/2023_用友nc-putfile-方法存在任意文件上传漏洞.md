---
title: 用友NC putFile 方法存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友NC
published: '2023-12-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pYfWcNXATVgT54EMfZvp6D1Rgmmgxx_kbBjd3GRf0BqcXC4aUSn-wwT3IGoEE06Y6ZZf-C4cGtCtuofD1_hw8I6AyI3O34dF9y-gOKoA8io
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FFileManager%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-ncc-LfwFileUploadServlet-rce.html
- https://cn-sec.com/archives/2594614.html
- https://starmap.dbappsecurity.com.cn/info/6974
- https://www.cnblogs.com/cn-gov/p/14134013.html
- https://blog.csdn.net/m0_73334898/article/details/139041413
- https://cangqingzhe.github.io/2021/10/23/%E7%94%A8%E5%8F%8BNC6-5%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://cn-sec.com/archives/2235969.html
- https://blog.csdn.net/qq_36618918/article/details/137913219
- https://www.saury.net/1267.html
- https://cn-sec.com/archives/2890996.html
- https://avd.aliyun.com/detail?id=AVD-2022-1158605
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud_importhttpscer%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
---

# 用友NC putFile 方法存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pYfWcNXATVgT54EMfZvp6D1Rgmmgxx_kbBjd3GRf0BqcXC4aUSn-wwT3IGoEE06Y6ZZf-C4cGtCtuofD1_hw8I6AyI3O34dF9y-gOKoA8io) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友NC
- **收录日期**：2023-12-04
- **PoC 状态**：Not yet public

## 描述

用友Ufida file接口 putFile方法存在任意文件上传漏洞，可上传木马文件控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FFileManager%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-ncc-LfwFileUploadServlet-rce.html
- https://cn-sec.com/archives/2594614.html
- https://starmap.dbappsecurity.com.cn/info/6974
- https://www.cnblogs.com/cn-gov/p/14134013.html
- https://blog.csdn.net/m0_73334898/article/details/139041413
- https://cangqingzhe.github.io/2021/10/23/%E7%94%A8%E5%8F%8BNC6-5%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://cn-sec.com/archives/2235969.html
- https://blog.csdn.net/qq_36618918/article/details/137913219
- https://www.saury.net/1267.html
- https://cn-sec.com/archives/2890996.html
- https://avd.aliyun.com/detail?id=AVD-2022-1158605
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud_importhttpscer%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
