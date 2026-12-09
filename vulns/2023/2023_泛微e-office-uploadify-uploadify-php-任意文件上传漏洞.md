---
title: 泛微E-Office /uploadify/uploadify.php 任意文件上传漏洞
cve: ''
severity: 严重
type: 逻辑漏洞
vendor: 泛微
product: 泛微E-Office
published: '2023-05-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S_MAac38LqZ4FEG6ynjR9deJPi3JqU_fsWQ6u_G5ONAZZ1-WDbA2XSueZuz4gX82t8sTu1NAAcznqc3XAWwQ1mOHLMh2fHItEcWahtGYhEH-ADw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-office-uploadify.php%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/1zzZ/p/17751575.html
- https://download.sangfor.com.cn/a88354b04cff4ea09df46f60dae4592f.pdf
- https://xxzx.aku.edu.cn/info/1222/2054.htm
- https://github.com/J1ezds/Vulnerability-Wiki-page/blob/main/oa/%E6%B3%9B%E5%BE%AEOA-E-Office-uploadify-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://vuldb.com/vuln/228777
- https://developer.aliyun.com/article/1564877
- https://blog.csdn.net/qq_41904294/article/details/130832416
- https://avd.aliyun.com/detail?id=AVD-2021-914246
- https://www.sbr-info.com/fuwu/ld/641.html
---

# 泛微E-Office /uploadify/uploadify.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S_MAac38LqZ4FEG6ynjR9deJPi3JqU_fsWQ6u_G5ONAZZ1-WDbA2XSueZuz4gX82t8sTu1NAAcznqc3XAWwQ1mOHLMh2fHItEcWahtGYhEH-ADw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：逻辑漏洞
- **影响产品**：泛微E-Office
- **收录日期**：2023-05-12
- **PoC 状态**：Not yet public

## 描述

Weaver E-Office是中国泛微科技（Weaver）公司的一个协同办公系统。 Weaver E-Office 9.5版本存在代码问题漏洞，该漏洞源于文件/inc/jquery/uploadify/uploadify.php存在问题，对参数Filedata的操作会导致不受限制的上传。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-office-uploadify.php%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/1zzZ/p/17751575.html
- https://download.sangfor.com.cn/a88354b04cff4ea09df46f60dae4592f.pdf
- https://xxzx.aku.edu.cn/info/1222/2054.htm
- https://github.com/J1ezds/Vulnerability-Wiki-page/blob/main/oa/%E6%B3%9B%E5%BE%AEOA-E-Office-uploadify-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://vuldb.com/vuln/228777
- https://developer.aliyun.com/article/1564877
- https://blog.csdn.net/qq_41904294/article/details/130832416
- https://avd.aliyun.com/detail?id=AVD-2021-914246
- https://www.sbr-info.com/fuwu/ld/641.html
