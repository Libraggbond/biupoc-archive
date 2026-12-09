---
title: FineCMS down_file 模块允许远程文件下载
cve: ''
severity: 高危
type: 文件读取
vendor: finecms
product: FineCMS
published: '2023-03-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W2FrDocQNrCa_o1KbQ9ZrdmA13LoZFwy9XET31Vd8q3UDadxXfizDBzumEIS2mrCPjfDQ_4IX7PWz5PuRLUuXE74-QUk_cJrtqrt
references:
- https://blog.csdn.net/weixin_39610229/article/details/115573753
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-08868
- https://avd.aliyun.com/detail?id=AVD-2021-910259
- https://cn-sec.com/archives/68436.html
- https://blog.csdn.net/weixin_42311115/article/details/115573771
- https://blog.csdn.net/weixin_30907935/article/details/98424220
- https://blog.csdn.net/Miracle_ze/article/details/126347577
- https://blog.csdn.net/m0_65150886/article/details/135459896
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/FineCMS/FineCMS_v5.0.8%E4%B8%A4%E5%A4%84getshell/
---

# FineCMS down_file 模块允许远程文件下载

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W2FrDocQNrCa_o1KbQ9ZrdmA13LoZFwy9XET31Vd8q3UDadxXfizDBzumEIS2mrCPjfDQ_4IX7PWz5PuRLUuXE74-QUk_cJrtqrt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：FineCMS
- **收录日期**：2023-03-23
- **PoC 状态**：Not yet public

## 描述

FineCMS5.0.8及版本以下里面有一个down_file函数.可以从远程下载文件到本地服务器.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/weixin_39610229/article/details/115573753
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-08868
- https://avd.aliyun.com/detail?id=AVD-2021-910259
- https://cn-sec.com/archives/68436.html
- https://blog.csdn.net/weixin_42311115/article/details/115573771
- https://blog.csdn.net/weixin_30907935/article/details/98424220
- https://blog.csdn.net/Miracle_ze/article/details/126347577
- https://blog.csdn.net/m0_65150886/article/details/135459896
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/01-CMS%E6%BC%8F%E6%B4%9E/FineCMS/FineCMS_v5.0.8%E4%B8%A4%E5%A4%84getshell/
