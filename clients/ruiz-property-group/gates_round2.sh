#!/bin/sh
case "$1" in
c1) for f in site/index.html site/we-buy-houses.html site/property-management.html web/out/index.html web/out/properties/index.html web/out/owners/index.html web/out/we-buy-houses/index.html web/out/property-management/index.html; do grep -q 233-0110 "$f" || { echo "missing phone in $f"; exit 1; }; done; echo PHONE_ALL_PAGES_OK ;;
c4) if grep -rEq '4\.9|1,200|98\.4|8%|10%' web/app web/components; then echo FOUND; exit 1; fi; echo NO_INVENTED_FIGURES_OK ;;
c5) if grep -rEqi 'eyebrow|portal' web/app web/components; then echo FOUND; exit 1; fi; echo NO_BANNED_OK ;;
esac
