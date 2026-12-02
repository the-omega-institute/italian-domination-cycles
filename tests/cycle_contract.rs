//! Model the counts at deficits 0, 1 and 2 for cycles of length at least three.
//! With no zeros, one chooses zero, one or two vertices to change from 2 to 1.
//! At deficit 2 a single zero also contributes: both its neighbors are 2.
use vstd::prelude::*;

verus! {

spec fn deficit_two_counts(n: int) -> int {
    n + n * (n - 1) / 2
}

proof fn small_and_last_rows() {
    assert(deficit_two_counts(3) == 6) by (compute);
    assert(deficit_two_counts(4) == 10) by (compute);
    assert(deficit_two_counts(100) == 5050) by (compute);
}

pub fn example_rows() -> (rows: &'static str)
    ensures rows@ == "n\tall_twos\tone_one\tdeficit_two\n3\t1\t3\t6\n4\t1\t4\t10\n100\t1\t100\t5050\n"@,
{
    include_str!("cycle_expectations.tsv")
}

pub fn archive_sources() -> (&'static str, &'static str, &'static str, &'static str, &'static str) {
    (include_str!("../generate_data.py"), include_str!("../validate_deficits.py"),
     include_str!("check_archive.py"), include_str!("check_generator.py"), include_str!("../.config/mise/conf.d/archive-math.toml"))
}

}
