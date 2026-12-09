---
title: PHPUnit eval-stdin.php 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: php
product: PHP
published: '2017-06-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oMIwX4uaBPNLc1aymq2kEhQLpUf0sC73K-CWnliUhHKImF6oXj9QihLKmXIdzbenJdWTpmjvkTjwyUvOHG58JoW67olxp_YM4uQ
references:
- https://github.com/vulhub/vulhub/blob/master/phpunit/CVE-2017-9841/README.zh-cn.md
- https://zhuanlan.zhihu.com/p/20347974367
- https://comate.baidu.com/zh/page/w24izeyik8h
- https://blog.csdn.net/rainy/article/details/150086018
- https://stack.chaitin.com/vuldb/detail/4bb87da6-0e4e-49a0-b4d3-184660a731d2
- https://peiqi.wgpsec.org/wiki/frame/PHPUnit/PHPUnit%20eval-stdin.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2017-9841.html
- https://zgao.top/cve-2017-9841-phpunit-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://developer.aliyun.com/article/1099627
- https://nvd.nist.gov/vuln/detail/cve-2017-9841
- https://support.alertlogic.com/hc/en-us/articles/115005711043-PHPUnit-eval-stdin-php-Unauthenticated-RCE
- https://github.com/K3ysTr0K3R/CVE-2017-9841-EXPLOIT
---

# PHPUnit eval-stdin.php 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oMIwX4uaBPNLc1aymq2kEhQLpUf0sC73K-CWnliUhHKImF6oXj9QihLKmXIdzbenJdWTpmjvkTjwyUvOHG58JoW67olxp_YM4uQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2017-06-28
- **PoC 状态**：Not yet public

## 描述

PHPUnit是其中的一个基于PHP的测试框架。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/vulhub/vulhub/blob/master/phpunit/CVE-2017-9841/README.zh-cn.md
- https://zhuanlan.zhihu.com/p/20347974367
- https://comate.baidu.com/zh/page/w24izeyik8h
- https://blog.csdn.net/rainy/article/details/150086018
- https://stack.chaitin.com/vuldb/detail/4bb87da6-0e4e-49a0-b4d3-184660a731d2
- https://peiqi.wgpsec.org/wiki/frame/PHPUnit/PHPUnit%20eval-stdin.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2017-9841.html
- https://zgao.top/cve-2017-9841-phpunit-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://developer.aliyun.com/article/1099627
- https://nvd.nist.gov/vuln/detail/cve-2017-9841
- https://support.alertlogic.com/hc/en-us/articles/115005711043-PHPUnit-eval-stdin-php-Unauthenticated-RCE
- https://github.com/K3ysTr0K3R/CVE-2017-9841-EXPLOIT
